<?php
declare(strict_types=1);

ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function finish(int $status): never
{
    http_response_code($status);
    echo json_encode(['ok' => $status === 200]);
    exit;
}

set_exception_handler(static function (Throwable $error): void {
    finish(503);
});

function formText(array $fields, string $key, int $maxChars, bool $multiline = false): string
{
    $value = $fields[$key] ?? '';
    $controls = $multiline ? '/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/' : '/[\x00-\x1F\x7F]/';
    if (!is_string($value) || preg_match($controls, $value)
        || preg_match('/\A.{0,' . $maxChars . '}\z/us', $value) !== 1) {
        finish(422);
    }
    return trim($value);
}

function emailPayload(string $kind, array $fields): array
{
    $newsletter = $kind === 'newsletter';
    $allowed = $newsletter ? ['name-2'] : ['Name-3', 'Email', 'field', 'field-2'];
    if (array_diff(array_keys($fields), $allowed)) {
        finish(422);
    }
    $email = formText($fields, $newsletter ? 'name-2' : 'Email', 254);
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        finish(422);
    }
    if ($newsletter) {
        return [
            'subject' => 'Cerere de abonare la newsletter',
            'text' => "Adresă pentru abonare: {$email}",
            'reply_to' => $email,
        ];
    }

    $name = formText($fields, 'Name-3', 256);
    $service = formText($fields, 'field', 256);
    $message = formText($fields, 'field-2', 5000, true);
    if ($name === '') {
        finish(422);
    }
    return [
        'subject' => 'Solicitare prin site-ul Avant Solutions',
        'text' => "Nume: {$name}\nE-mail: {$email}\nServiciu: {$service}\n\n{$message}",
        'reply_to' => $email,
    ];
}

// Keep a bounded, locked counter file outside the web root. No form content is stored.
function reserveSend(string $apiKey, string $address): void
{
    $namespace = hash_hmac('sha256', __FILE__, $apiKey);
    $directory = sys_get_temp_dir() . DIRECTORY_SEPARATOR . 'avant-forms-' . substr($namespace, 0, 32);
    if ((!is_dir($directory) && !@mkdir($directory, 0700) && !is_dir($directory)) || is_link($directory)) {
        finish(503);
    }
    $file = @fopen($directory . DIRECTORY_SEPARATOR . 'limits.json', 'c+b');
    if (!$file || !flock($file, LOCK_EX)) {
        finish(503);
    }
    $now = time();
    $contents = stream_get_contents($file);
    $state = $contents === '' ? [] : json_decode($contents, true, 6, JSON_THROW_ON_ERROR);
    $recent = array_values(array_filter($state, static fn(array $item): bool => $item[0] > $now - 3600));
    $client = hash_hmac('sha256', $address, $apiKey);
    $clientCount = 0;
    foreach ($recent as [$timestamp, $visitor]) {
        if ($visitor === $client && $timestamp > $now - 900) {
            $clientCount++;
        }
    }
    if ($clientCount >= 5 || count($recent) >= 100) {
        header('Retry-After: 900');
        finish(429);
    }
    $recent[] = [$now, $client];
    $json = json_encode($recent, JSON_THROW_ON_ERROR);
    if (!rewind($file) || !ftruncate($file, 0) || fwrite($file, $json) !== strlen($json) || !fflush($file)) {
        finish(503);
    }
    fclose($file);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    finish(405);
}
if (($_SERVER['HTTP_ORIGIN'] ?? '') !== 'https://avantsolutions.ro') {
    finish(403);
}
if (strtolower(trim(explode(';', $_SERVER['CONTENT_TYPE'] ?? '')[0])) !== 'application/json') {
    finish(415);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 32768) {
    finish(413);
}
$body = file_get_contents('php://input', false, null, 0, 32769);
if ($body === false || strlen($body) > 32768) {
    finish(413);
}
$input = json_decode($body, false, 6);
if (!is_object($input) || !in_array($input->kind ?? null, ['contact', 'newsletter'], true)
    || !is_object($input->fields ?? null)) {
    finish(400);
}
$payload = emailPayload($input->kind, (array) $input->fields);

$configPath = dirname(__DIR__, 2) . DIRECTORY_SEPARATOR . 'avant-resend.php';
$config = is_file($configPath) ? require $configPath : [];
$apiKey = getenv('RESEND_API_KEY') ?: ($config['api_key'] ?? '');
$from = getenv('RESEND_FROM_EMAIL') ?: ($config['from_email'] ?? '');
if (!is_string($apiKey) || !preg_match('/\Are_[a-zA-Z0-9_-]+\z/', $apiKey)
    || !is_string($from) || !filter_var($from, FILTER_VALIDATE_EMAIL) || !function_exists('curl_init')) {
    finish(503);
}

reserveSend($apiKey, $_SERVER['REMOTE_ADDR'] ?? 'unknown');
$payload['from'] = $from;
$payload['to'] = ['office@avantsolutions.ro'];
$request = curl_init('https://api.resend.com/emails');
curl_setopt_array($request, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_FOLLOWLOCATION => false,
    CURLOPT_CONNECTTIMEOUT => 3,
    CURLOPT_TIMEOUT => 12,
    CURLOPT_USERAGENT => 'AvantSolutions-Forms/1.0',
    CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $apiKey, 'Content-Type: application/json'],
    CURLOPT_POSTFIELDS => json_encode($payload, JSON_THROW_ON_ERROR),
]);
$response = curl_exec($request);
$status = curl_getinfo($request, CURLINFO_RESPONSE_CODE);
if (!is_string($response) || $status < 200 || $status >= 300) {
    finish(503);
}
$receipt = json_decode($response, true);
finish(is_string($receipt['id'] ?? null) && $receipt['id'] !== '' ? 200 : 503);
