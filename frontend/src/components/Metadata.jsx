const baseStyle = {
  position: 'absolute',
  fontFamily: "var(--font-mono)",
  fontSize: '1.1rem',
  fontWeight: 'bold',
  color: '#FF5400',
  textTransform: 'none',
  zIndex: 30,
  textShadow: '1px 1px 0 rgba(255,255,255,0.9)',
};

export default function Metadata() {
  return (
    <>
      <div style={{ ...baseStyle, top: '7rem', right: '2rem', textAlign: 'right', transform: 'rotate(3deg)' }}>
        SYS.REQ: 89.2A<br />
        SCALE: 1:100<br />
        PROJ_ID: 00-VX-9
      </div>
      <div style={{ ...baseStyle, bottom: '3rem', left: '2rem', transform: 'rotate(-86deg)', transformOrigin: 'bottom left' }}>
        LAT: 51&deg;30&apos;26&quot;N<br />
        LON: 0&deg;07&apos;39&quot;W
      </div>
    </>
  );
}
