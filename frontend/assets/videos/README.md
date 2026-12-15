# Optional homepage background video

The homepage has a static charcoal fallback and does not request a video when
this directory is empty. To enable the video background, place a legally
licensed, compressed H.264 MP4 at:

`frontend/assets/videos/cyber-safety-hero.mp4`

Use footage you own or have permission to publish, and keep a copy of the
licence or attribution requirements with your asset. The homepage checks that
the local file exists before attaching it to the muted, looping video element.
It skips video loading when reduced motion is enabled.
