
import React from 'react';
import { Box, Typography } from '@mui/material';
import MapView from '../../components/map/MapView';

const MapTab = () => {
  return (
    <Box sx={{ p: 3, height: '100%' }}>
      <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
        Kindergarten Map
      </Typography>
      <MapView />
    </Box>
  );
};

export default MapTab;
