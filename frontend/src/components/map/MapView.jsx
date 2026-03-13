
import React from 'react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import { Box, Typography, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Leaflet icon issue fix
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
    iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon-2x.png',
    iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png',
});

const MapView = () => {
    const { data: locations, isLoading } = useQuery({ 
        queryKey: ['kindergartenLocations'], 
        queryFn: api.getKindergartenLocations 
    });

    const tashkentCenter = [41.311081, 69.240562]; // Default center

    if (isLoading) return <CircularProgress />;

    return (
        <MapContainer center={tashkentCenter} zoom={12} style={{ height: '100%', width: '100%' }}>
            <TileLayer
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            />
            {locations?.map(k => (
                <Marker key={k.id} position={k.position}>
                    <Popup>
                        <Typography variant="h6">{k.name}</Typography>
                        <Typography>Status: {k.status}</Typography>
                        <Typography>Children: {k.childCount}</Typography>
                    </Popup>
                </Marker>
            ))}
        </MapContainer>
    );
};

export default MapView;
