
import React, { useMemo } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Paper, Typography, Box, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';

// Copied from PaymentsTable to have data to work with
const mockPayments = [
    { id: 1, amount: 100000, status: 'paid', date: '2024-01-15' },
    { id: 2, amount: 150000, status: 'paid', date: '2024-01-20' },
    { id: 3, amount: 250000, status: 'paid', date: '2024-02-10' },
    { id: 4, amount: 200000, status: 'cancelled', date: '2024-02-15' }, // Should be ignored
    { id: 5, amount: 250000, status: 'paid', date: '2024-03-05' },
    { id: 6, amount: 120000, status: 'pending', date: '2024-03-10' }, // Should be ignored
    { id: 7, amount: 100000, status: 'paid', date: '2024-03-22' },
    { id: 8, amount: 300000, status: 'paid', date: '2024-04-01' },
    { id: 9, amount: 180000, status: 'paid', date: '2024-04-18' },
    { id: 10, amount: 220000, status: 'paid', date: '2024-05-05' },
    { id: 11, amount: 130000, status: 'paid', date: '2024-05-19' },
    { id: 12, amount: 150000, status: 'paid', date: '2024-06-03' },
];

const fetchPaymentsData = () => new Promise(res => setTimeout(() => res(mockPayments), 500));

const MonthlyRevenueChart = () => {

    const { data: payments, isLoading } = useQuery({ 
        queryKey: ['paymentsForChart'], // Use a new key to avoid conflicts
        queryFn: fetchPaymentsData
    });

    const chartData = useMemo(() => {
        const monthlyTotals = {};
        if (payments) {
            payments.forEach(p => {
                if (p.status === 'paid') {
                    const month = new Date(p.date).toLocaleString('default', { month: 'short' });
                    if (!monthlyTotals[month]) {
                        monthlyTotals[month] = 0;
                    }
                    monthlyTotals[month] += p.amount;
                }
            });
        }

        // Ensure chronological order for the chart
        const monthOrder = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
        
        return monthOrder.map(month => ({
            name: month,
            Revenue: monthlyTotals[month] || 0,
        })).filter(d => d.Revenue > 0); // Only show months with revenue

    }, [payments]);

    if (isLoading) return <CircularProgress />;

    return (
        <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6">Monthly Revenue</Typography>
            <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis tickFormatter={(value) => `${value / 1000}k`} />
                    <Tooltip formatter={(value) => `${value.toLocaleString()} UZS`} />
                    <Legend />
                    <Bar dataKey="Revenue" fill="#8884d8" />
                </BarChart>
            </ResponsiveContainer>
        </Paper>
    );
};

export default MonthlyRevenueChart;
