import { useEffect, useState } from "react"
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet"
import "leaflet/dist/leaflet.css"

export default function MainMapTab() {

  const [kindergartens, setKindergartens] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchKindergartens = async () => {
    try {
      const res = await fetch("/api/kindergartens")
      const data = await res.json()

      setKindergartens(data.kindergartens || [])
    } catch (err) {
      console.error("Map load error", err)
    }

    setLoading(false)
  }

  useEffect(() => {
    fetchKindergartens()
  }, [])

  if (loading) {
    return (
      <div style={{ padding: 20 }}>
        Xarita yuklanmoqda...
      </div>
    )
  }

  return (
    <MapContainer
      center={[41.3111, 69.2797]}
      zoom={12}
      style={{ height: "100vh", width: "100%" }}
    >

      <TileLayer
        attribution="OpenStreetMap"
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />

      {kindergartens.map((kg) => (

        <Marker
          key={kg.id}
          position={[kg.lat, kg.lon]}
        >

          <Popup>

            <b>{kg.name}</b>

            <br />

            № {kg.number}

            <br />

            {kg.address}

            <br />

            📞 {kg.phone}

          </Popup>

        </Marker>

      ))}

    </MapContainer>
  )
}