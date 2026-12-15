(function () {
  'use strict';

  var video = document.querySelector('[data-hero-video]');
  if (!video || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  function startCanvasVideoStream() {
    if (typeof HTMLCanvasElement === 'undefined') return;
    var canvas = document.createElement('canvas');
    if (typeof canvas.captureStream !== 'function') return;

    canvas.width = 1280;
    canvas.height = 720;
    var ctx = canvas.getContext('2d');
    if (!ctx) return;

    var nodes = [];
    for (var i = 0; i < 28; i++) {
      nodes.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        vx: (Math.random() - 0.5) * 0.45,
        vy: (Math.random() - 0.5) * 0.45,
        r: 1.5 + Math.random() * 2,
        accent: i % 5 === 0,
      });
    }

    var scanY = 0;
    function renderFrame() {
      ctx.fillStyle = '#111111';
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      // Subtle architectural grid
      ctx.strokeStyle = 'rgba(255, 255, 255, 0.045)';
      ctx.lineWidth = 1;
      for (var gx = 0; gx < canvas.width; gx += 64) {
        ctx.beginPath();
        ctx.moveTo(gx, 0);
        ctx.lineTo(gx, canvas.height);
        ctx.stroke();
      }
      for (var gy = 0; gy < canvas.height; gy += 64) {
        ctx.beginPath();
        ctx.moveTo(0, gy);
        ctx.lineTo(canvas.width, gy);
        ctx.stroke();
      }

      // Precision scan line
      scanY = (scanY + 0.9) % canvas.height;
      var grad = ctx.createLinearGradient(0, scanY - 40, 0, scanY + 2);
      grad.addColorStop(0, 'rgba(255, 107, 0, 0)');
      grad.addColorStop(1, 'rgba(255, 107, 0, 0.16)');
      ctx.fillStyle = grad;
      ctx.fillRect(0, scanY - 40, canvas.width, 42);

      // Network links and nodes
      for (var i = 0; i < nodes.length; i++) {
        var a = nodes[i];
        a.x += a.vx;
        a.y += a.vy;
        if (a.x < 0 || a.x > canvas.width) a.vx *= -1;
        if (a.y < 0 || a.y > canvas.height) a.vy *= -1;

        for (var j = i + 1; j < nodes.length; j++) {
          var b = nodes[j];
          var dx = a.x - b.x;
          var dy = a.y - b.y;
          var dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 190) {
            var alpha = (1 - dist / 190) * 0.16;
            ctx.strokeStyle = (a.accent || b.accent)
              ? 'rgba(255, 107, 0, ' + alpha.toFixed(3) + ')'
              : 'rgba(217, 221, 227, ' + alpha.toFixed(3) + ')';
            ctx.beginPath();
            ctx.moveTo(a.x, a.y);
            ctx.lineTo(b.x, b.y);
            ctx.stroke();
          }
        }
      }

      for (var k = 0; k < nodes.length; k++) {
        var n = nodes[k];
        ctx.fillStyle = n.accent ? 'rgba(255, 107, 0, 0.75)' : 'rgba(255, 255, 255, 0.45)';
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fill();
      }

      requestAnimationFrame(renderFrame);
    }

    renderFrame();
    try {
      var stream = canvas.captureStream(24);
      video.srcObject = stream;
      var p = video.play();
      if (p && typeof p.then === 'function') {
        p.then(function () {
          video.classList.add('is-playing');
        }).catch(function () {});
      } else {
        video.classList.add('is-playing');
      }
    } catch (e) {
      // Dark architectural background remains visible
    }
  }

  var scriptEl = document.currentScript;
  if (scriptEl && scriptEl.src) {
    var assetUrl = new URL('../assets/videos/cyber-safety-hero.mp4', scriptEl.src);
    fetch(assetUrl.href, { method: 'HEAD' })
      .then(function (response) {
        if (!response.ok) {
          startCanvasVideoStream();
          return;
        }
        var source = document.createElement('source');
        source.src = assetUrl.href;
        source.type = 'video/mp4';
        video.appendChild(source);
        video.addEventListener('playing', function () {
          video.classList.add('is-playing');
        }, { once: true });
        video.addEventListener('error', function () {
          video.classList.remove('is-playing');
          video.removeAttribute('src');
          startCanvasVideoStream();
        }, { once: true });
        video.load();
        var playback = video.play();
        if (playback && typeof playback.catch === 'function') {
          playback.catch(function () {
            startCanvasVideoStream();
          });
        }
      })
      .catch(function () {
        startCanvasVideoStream();
      });
  } else {
    startCanvasVideoStream();
  }
})();
