import ClothingCard from "./ClothingCard"

function ClothingSlider({ title, items }) {
  return (
    <div className="mb-14">
      <div className="flex items-center justify-between mb-5">
        <h2 className="text-3xl font-semibold text-[#748DAE]">
          {title}
        </h2>

        <button className="bg-[#9ECAD6] text-white px-5 py-2 rounded-full hover:bg-[#748DAE] transition-all duration-300">
          + Add
        </button>
      </div>

      <div className="flex gap-6 overflow-x-auto pb-4">
        {items.map((item) => (
          <ClothingCard
            key={item.id}
            image={item.image}
          />
        ))}
      </div>
    </div>
  )
}

export default ClothingSlider