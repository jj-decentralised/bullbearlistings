const baseStyle = {
  position: 'absolute',
  zIndex: 5,
};

const sheet1Style = {
  ...baseStyle,
  width: '40vw',
  height: '60vh',
  top: '15vh',
  left: '10vw',
  transform: 'rotate(-4deg)',
  border: '4px solid #F72585',
  borderRadius: '40px 10px 50px 20px / 10px 50px 20px 40px',
  boxShadow: '12px 12px 0px rgba(72, 12, 168, 0.2)',
  background: 'rgba(255, 255, 255, 0.5)',
};

const sheet2Style = {
  ...baseStyle,
  width: '35vw',
  height: '50vh',
  bottom: '10vh',
  right: '15vw',
  transform: 'rotate(5deg)',
  background: 'rgba(255, 84, 0, 0.05)',
  border: '4px dashed #480CA8',
  borderRadius: '15px 60px 20px 45px / 60px 15px 45px 20px',
  boxShadow: '-8px 15px 0px rgba(247, 37, 133, 0.2)',
};

export default function PaperSheets() {
  return (
    <>
      <div style={sheet1Style} />
      <div style={sheet2Style} />
    </>
  );
}
