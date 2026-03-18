import { useEffect, useRef } from 'react';

function generateDataString() {
  const types = [
    () => (Math.random() * 10000).toFixed(2),
    () => '+' + (Math.random() * 5).toFixed(4) + '%',
    () => '0x' + Math.floor(Math.random() * 16777215).toString(16).toUpperCase(),
    () => (Math.random() > 0.5 ? 'LONG:' : 'SHRT:') + Math.floor(Math.random() * 500),
  ];
  return types[Math.floor(Math.random() * types.length)]();
}

class Particle {
  constructor(width, height) {
    this.width = width;
    this.height = height;
    this.x = Math.random() * width;
    this.y = Math.random() * height;
    this.text = generateDataString();
    this.size = Math.random() * 12 + 10;
    this.speedY = Math.random() * 0.4 + 0.1;
    this.opacity = Math.random() * 0.5 + 0.2;
    this.font = `bold ${this.size * 1.5}px 'Shadows Into Light', cursive`;
    this.isHighlight = Math.random() > 0.85;
  }

  update() {
    this.y -= this.speedY;
    if (Math.random() < 0.005) {
      this.text = generateDataString();
    }
    if (this.y < -50) {
      this.y = this.height + 50;
      this.x = Math.random() * this.width;
      this.text = generateDataString();
    }
  }

  draw(ctx) {
    ctx.font = this.font;
    ctx.fillStyle = this.isHighlight
      ? `rgba(255, 84, 0, ${this.opacity + 0.3})`
      : `rgba(72, 12, 168, ${this.opacity})`;
    ctx.fillText(this.text, this.x, this.y);
  }
}

export default function DataCanvas() {
  const canvasRef = useRef(null);
  const particlesRef = useRef([]);
  const animRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');

    function initParticles() {
      const width = window.innerWidth;
      const height = window.innerHeight * 0.6;
      canvas.width = width;
      canvas.height = height;

      const count = Math.floor(width / 15);
      particlesRef.current = [];
      for (let i = 0; i < count; i++) {
        particlesRef.current.push(new Particle(width, height));
      }
    }

    function animate() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      particlesRef.current.forEach((p) => {
        p.update();
        p.draw(ctx);
      });
      animRef.current = requestAnimationFrame(animate);
    }

    function handleResize() {
      initParticles();
    }

    window.addEventListener('resize', handleResize);
    initParticles();
    animate();

    return () => {
      window.removeEventListener('resize', handleResize);
      if (animRef.current) cancelAnimationFrame(animRef.current);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      style={{
        position: 'absolute',
        bottom: 0,
        left: 0,
        width: '100vw',
        height: '60vh',
        zIndex: 15,
        pointerEvents: 'none',
        WebkitMaskImage: 'linear-gradient(to bottom, transparent, black 40%)',
        maskImage: 'linear-gradient(to bottom, transparent, black 40%)',
      }}
    />
  );
}
