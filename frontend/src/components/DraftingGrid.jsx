const gridStyle = {
  position: 'absolute',
  top: 0,
  left: 0,
  width: '100vw',
  height: '100vh',
  backgroundImage:
    'linear-gradient(85deg, var(--line-color) 2px, transparent 2px), linear-gradient(-5deg, var(--line-color) 2px, transparent 2px)',
  backgroundSize: '60px 65px',
  opacity: 0.6,
  zIndex: 0,
  pointerEvents: 'none',
};

const afterStyle = {
  content: '""',
  position: 'absolute',
  top: 0,
  left: 0,
  width: '100%',
  height: '100%',
  backgroundImage:
    'linear-gradient(88deg, rgba(72, 12, 168, 0.15) 1px, transparent 1px), linear-gradient(-2deg, rgba(72, 12, 168, 0.15) 1px, transparent 1px)',
  backgroundSize: '15px 18px',
  opacity: 0.8,
};

export default function DraftingGrid() {
  return (
    <div style={gridStyle}>
      <div style={afterStyle} />
    </div>
  );
}
