
import React from 'react';
import { Grid, Paper, Typography, Box, CircularProgress } from '@mui/material';
import { PeopleAlt, Business, AttachMoney, Warning } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api'; // Import the new API service

const StatCard = ({ title, value, icon, color }) => (
    <Paper sx={{ p: 2, display: 'flex', alignItems: 'center', height: '100%' }}>
        <Box sx={{ bgcolor: color, borderRadius: '50%', p: 1.5, mr: 2, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            {icon}
        </Box>
        <Box>
            <Typography variant="h6">{value}</Typography>
            <Typography color="textSecondary">{title}</Typography>
        </Box>
    </Paper>
);

const HomeTab = () => {
    // Use a query to fetch data from the centralized API service
    const { data: stats, isLoading, isError } = useQuery({
        queryKey: ['dashboardStats'],
        queryFn: api.getDashboardStats
    });

    if (isLoading) {
        return <CircularProgress />;
    }

    if (isError) {
        return <Typography color="error">Failed to load dashboard data.</Typography>;
    }

    const statItems = [
        { title: 'Total Children', value: stats.totalChildren, icon: <PeopleAlt sx={{ color: '#fff' }} />, color: '#1976d2' },
        { title: 'Total Clubs', value: stats.totalClubs, icon: <Business sx={{ color: '#fff' }} />, color: '#388e3c' },
        { title: 'Total Revenue (Paid)', value: `${stats.totalRevenue.toLocaleString()} UZS`, icon: <AttachMoney sx={{ color: '#fff' }} />, color: '#f57c00' },
        { title: 'Overdue Payments', value: stats.overduePayments, icon: <Warning sx={{ color: '#fff' }} />, color: '#d32f2f' }
    ];

    return (
        <Box sx={{ p: 3 }}>
             <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
                Dashboard
            </Typography>
            <Grid container spacing={3}>
                {statItems.map((item, index) => (
                    <Grid item xs={12} sm={6} md={3} key={index}>
                        <StatCard {...item} />
                    </Grid>
                ))}
            </Grid>
            {/* Other sections like recent activity or charts would go here */}
        </Box>
    );
};

export default HomeTab;
