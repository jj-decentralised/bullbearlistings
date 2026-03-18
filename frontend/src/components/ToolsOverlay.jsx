export default function ToolsOverlay() {
  return (
    <svg
      style={{
        position: 'absolute',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        zIndex: 10,
        pointerEvents: 'none',
      }}
      viewBox="0 0 100 100"
      preserveAspectRatio="none"
    >
      <path
        d="M 30,80 A 40,40 0 0,1 70,20"
        fill="none"
        stroke="#F72585"
        strokeWidth="4"
        strokeLinecap="round"
        strokeLinejoin="round"
        vectorEffect="non-scaling-stroke"
      />
      <path
        d="M 29,81 A 41.5,41.5 0 0,1 71,19"
        fill="none"
        stroke="#480CA8"
        strokeWidth="5"
        strokeLinecap="round"
        strokeLinejoin="round"
        strokeDasharray="12 18"
        vectorEffect="non-scaling-stroke"
      />
      <line
        x1="0" y1="65" x2="100" y2="65"
        stroke="#F72585"
        strokeWidth="4"
        strokeLinecap="round"
        vectorEffect="non-scaling-stroke"
      />
      <line
        x1="25" y1="0" x2="25" y2="100"
        stroke="#FF5400"
        strokeWidth="8"
        strokeLinecap="round"
        vectorEffect="non-scaling-stroke"
      />
      <polygon
        points="60,85 90,85 90,40"
        fill="rgba(247, 37, 133, 0.15)"
        stroke="#480CA8"
        strokeWidth="4"
        vectorEffect="non-scaling-stroke"
      />
      {[10, 15, 20, 30, 35, 40].map((x, i) => (
        <line
          key={i}
          x1={x} y1={i % 2 === 1 ? 64 : 63} x2={x} y2="65"
          stroke="#0B132B"
          strokeWidth="3"
          strokeLinecap="round"
          vectorEffect="non-scaling-stroke"
        />
      ))}
    </svg>
  );
}
