(() => {
  const video = document.getElementById('about-corporate-video');
  if (!video) return;

  // Set the playback properties before requesting autoplay on mobile browsers.
  video.defaultMuted = true;
  video.muted = true;
  video.playsInline = true;

  const startPlayback = () => {
    if (document.hidden || !video.paused) return;
    const playback = video.play();
    if (playback) {
      playback.catch(() => {
        // Keep playback accessible when the browser requires a user gesture.
        video.controls = true;
      });
    }
  };

  video.addEventListener('canplay', startPlayback, { once: true });
  document.addEventListener('visibilitychange', startPlayback);
  document.addEventListener('pointerdown', startPlayback, { once: true });
  document.addEventListener('keydown', startPlayback, { once: true });
  startPlayback();
})();
