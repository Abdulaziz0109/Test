
import React from 'react';
import { Box, Typography, CircularProgress } from '@mui/material';
import { DataGrid } from '@mui/x-data-grid';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const columns = [
    { field: 'id', headerName: 'ID', width: 90 },
    { field: 'name', headerName: 'Club Name', width: 250 },
    { field: 'teacher', headerName: 'Teacher', width: 200 },
    { field: 'capacity', headerName: 'Capacity', width: 150 },
];

const ClubsTab = () => {
    const { data: clubs, isLoading } = useQuery({ 
        queryKey: ['clubs'], 
        queryFn: api.getClubs
    });

    if (isLoading) return <CircularProgress />;

    return (
        <Box sx={{ p: 3, height: 'calc(100% - 48px)' }}>
            <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
                Clubs Management
            </Typography>
            <Box sx={{ height: '100%', width: '100%' }}>
                {clubs && <DataGrid
                    rows={clubs}
                    columns={columns}
                    pageSize={10}
                    rowsPerPageOptions={[10]}
                    checkboxSelection
                />}
            </Box>
        </Box>
    );
};

export default ClubsTab;
