
import React from 'react';
import { Box, Typography, Chip, CircularProgress } from '@mui/material';
import { DataGrid } from '@mui/x-data-grid';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const getStatusChip = (status) => {
    const style = {
        paid: { backgroundColor: '#4caf50', color: 'white' },
        pending: { backgroundColor: '#ff9800', color: 'white' },
        overdue: { backgroundColor: '#f44336', color: 'white' },
    };
    return <Chip label={status} style={style[status]} size="small" />;
};

const columns = [
    { field: 'id', headerName: 'Payment ID', width: 120 },
    { field: 'childName', headerName: "Child's Name", width: 200 },
    { 
        field: 'amount', 
        headerName: 'Amount', 
        width: 150,
        valueFormatter: (params) => `${params.value.toLocaleString()} UZS`
    },
    { field: 'date', headerName: 'Date', width: 150 },
    { 
        field: 'status', 
        headerName: 'Status', 
        width: 120,
        renderCell: (params) => getStatusChip(params.value)
    },
];

const PaymentsTab = () => {
    const { data: payments, isLoading } = useQuery({ 
        queryKey: ['payments'], 
        queryFn: api.getPayments
    });

    if (isLoading) return <CircularProgress />;

    return (
        <Box sx={{ p: 3, height: 'calc(100% - 48px)' }}>
            <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
                Payment History
            </Typography>
            <Box sx={{ height: '100%', width: '100%' }}>
                {payments && <DataGrid
                    rows={payments}
                    columns={columns}
                    pageSize={10}
                    rowsPerPageOptions={[10]}
                />}
            </Box>
        </Box>
    );
};

export default PaymentsTab;
