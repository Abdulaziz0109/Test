
import React from 'react';
import { Box, Typography, CircularProgress } from '@mui/material';
import { DataGrid } from '@mui/x-data-grid';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const columns = [
    { field: 'id', headerName: 'ID', width: 90 },
    { field: 'name', headerName: 'Name', width: 200 },
    { field: 'age', headerName: 'Age', width: 100 },
    { field: 'group', headerName: 'Group', width: 150 },
];

const ChildrenTab = () => {
    const { data: children, isLoading } = useQuery({ 
        queryKey: ['children'], 
        queryFn: api.getChildren 
    });

    if (isLoading) return <CircularProgress />;

    return (
        <Box sx={{ p: 3, height: 'calc(100% - 48px)' }}>
            <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
                Children Management
            </Typography>
            <Box sx={{ height: '100%', width: '100%' }}>
               {children && <DataGrid
                    rows={children}
                    columns={columns}
                    pageSize={10}
                    rowsPerPageOptions={[10]}
                    checkboxSelection
                />}
            </Box>
        </Box>
    );
};

export default ChildrenTab;
