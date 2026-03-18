import DraftingGrid from './components/DraftingGrid'
import Header from './components/Header'
import PaperSheets from './components/PaperSheets'
import ToolsOverlay from './components/ToolsOverlay'
import Crosshairs from './components/Crosshairs'
import Metadata from './components/Metadata'
import HeroSection from './components/HeroSection'
import DataCanvas from './components/DataCanvas'

function App() {
  return (
    <>
      <DraftingGrid />
      <Header />
      <PaperSheets />
      <ToolsOverlay />
      <Crosshairs />
      <Metadata />
      <HeroSection />
      <DataCanvas />
    </>
  )
}

export default App
