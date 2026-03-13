
import React, { useMemo } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Paper, Typography, Box, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';

// Mock data combining attendance records with clubs
const mockAttendance = [
    // Chess Club (High attendance)
    { club_id: 1, club_name: 'Chess Club', status: 'present' }, { club_id: 1, status: 'present' }, { club_id: 1, status: 'present' }, { club_id: 1, status: 'absent' },
    // Art & Craft (Medium attendance)
    { club_id: 2, club_name: 'Art & Craft', status: 'present' }, { club_id: 2, status: 'present' }, { club_id: 2, status: 'absent' }, { club_id: 2, status: 'absent' },
    // Robotics (High attendance)
    { club_id: 3, club_name: 'Robotics', status: 'present' }, { club_id: 3, status: 'present' }, { club_id: 3, status: 'present' }, { club_id: 3, status: 'present' },
    // Kids Yoga (Low attendance)
    { club_id: 4, club_name: 'Kids Yoga', status: 'present' }, { club_id: 4, status: 'absent' }, { club_id: 4, status: 'absent' },
    // English Club (Perfect attendance)
    { club_id: 5, club_name: 'English Club', status: 'present' }, { club_id: 5, status: 'present' },
];

const fetchAttendanceData = () => new Promise(res => setTimeout(() => res(mockAttendance), 700));

const AttendanceRateChart = () => {

    const { data: attendance, isLoading } = useQuery({ 
        queryKey: ['attendanceRateData'], 
        queryFn: fetchAttendanceData 
    });

    const chartData = useMemo(() => {
        if (!attendance) return [];
        
        const stats = {}; // { club_id: { name, present, absent } }

        attendance.forEach(rec => {
            if (!stats[rec.club_id]) {
                stats[rec.club_id] = { name: rec.club_name, present: 0, absent: 0 };
            }
            if (rec.status === 'present') stats[rec.club_id].present++;
            if (rec.status === 'absent') stats[rec.club_id].absent++;
        });

        return Object.values(stats).map(club => {
            const total = club.present + club.absent;
            return {
                name: club.name,
                Rate: total > 0 ? Math.round((club.present / total) * 100) : 0,
            };
        });

    }, [attendance]);

    if (isLoading) return <CircularProgress />;

    return (
        <Paper sx={{ p: 2, height: 300 }}>
            <Typography variant="h6">Attendance Rate by Club (%)</Typography>
            <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis domain={[0, 100]} />
                    <Tooltip formatter={(value) => `${value}%`} />
                    <Bar dataKey="Rate" fill="#82ca9d" />
                </BarChart>
            </ResponsiveContainer>
        </Paper>
    );
};

export default AttendanceRateChart;
