import ClothingSlider from "./components/ClothingSlider"
import { tops, bottoms } from "./data/clothes"

function App() {
  return (
    <div className="min-h-screen bg-[#FFEAEA] p-10">
      <h1 className="text-5xl font-bold text-[#748DAE] mb-12">
        WardrobeAI
      </h1>

      <ClothingSlider
        title="Tops"
        items={tops}
      />

      <ClothingSlider
        title="Bottoms"
        items={bottoms}
      />
    </div>
  )
}

export default App