
import React, { useMemo } from 'react';
import { PieChart, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Paper, Typography, Box, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';

// Mock data from previous steps
const mockClubs = [
    { id: 1, name: 'Chess Club' },
    { id: 2, name: 'Art & Craft' },
    { id: 3, name: 'Robotics' },
    { id: 4, name: 'Kids Yoga' },
    { id: 5, name: 'English Speaking Club' },
];

const mockChildren = [
    { id: 1, name: 'Ali Valiyev', club_ids: [1, 3] },
    { id: 2, name: 'Zarina Karimova', club_ids: [2] },
    { id: 3, name: 'Timur Yusupov', club_ids: [3] },
    { id: 4, name: 'Lola Ahmedova', club_ids: [1, 2] },
    { id: 5, name: 'Ulugbek Nazarov', club_ids: [5] },
    { id: 6, name: 'Madina Aliyeva', club_ids: [3, 4] },
    { id: 10, name: 'Sardor Ismoilov', club_ids: [1, 5] },
    { id: 12, name: 'Gulnora Saidova', club_ids: [4] },
];

const fetchData = async () => {
    return new Promise(res => setTimeout(() => res({ clubs: mockClubs, children: mockChildren }), 500));
};

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#AF19FF'];

const ClubPopularityChart = () => {

    const { data, isLoading } = useQuery({ 
        queryKey: ['clubPopularityData'], 
        queryFn: fetchData 
    });

    const chartData = useMemo(() => {
        if (!data) return [];
        const { clubs, children } = data;
        const popularity = clubs.map(club => ({
            name: club.name,
            value: children.filter(c => c.club_ids.includes(club.id)).length
        }));
        return popularity.filter(p => p.value > 0); // Only show clubs with members
    }, [data]);

    if (isLoading) return <CircularProgress />;

    return (
        <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6">Club Popularity</Typography>
            <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                    <Pie
                        data={chartData}
                        cx="50%"
                        cy="50%"
                        labelLine={false}
                        outerRadius={80}
                        fill="#8884d8"
                        dataKey="value"
                        nameKey="name"
                        label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                    >
                        {chartData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                        ))}
                    </Pie>
                    <Tooltip formatter={(value, name) => [value, name]} />
                    <Legend />
                </PieChart>
            </ResponsiveContainer>
        </Paper>
    );
};

export default ClubPopularityChart;
