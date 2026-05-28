function ClothingCard({ image }) {
  return (
    <div className="min-w-[220px] h-[280px] bg-white rounded-3xl overflow-hidden shadow-lg hover:scale-105 transition-all duration-300 cursor-pointer">
      <img
        src={image}
        alt="clothing"
        className="w-full h-full object-cover"
      />
    </div>
  )
}

export default ClothingCard