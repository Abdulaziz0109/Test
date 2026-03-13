
import React, { useMemo } from 'react';
import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText, CircularProgress, Tooltip } from '@mui/material';
import { BarChart as BarChartIcon } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const LowAttendanceAlerts = () => {
    const { data, isLoading } = useQuery({ 
        queryKey: ['analyticsData'], // Use the same common query key
        queryFn: api.getAnalyticsData 
    });

    const lowAttendanceClubs = useMemo(() => {
        if (!data) return [];
        const { clubs, children, attendance } = data;
        const threshold = 50; // Alert if attendance is below 50%

        return clubs.map(club => {
            const clubMembers = children.filter(c => c.club_ids.includes(club.id));
            if (clubMembers.length === 0) {
                return { ...club, attendanceRate: 100, reason: 'No members yet' };
            }

            const totalPossibleSessions = clubMembers.length;
            const attendedSessions = attendance.filter(a => a.club_id === club.id && a.status === 'present').length;
            
            const attendanceRate = totalPossibleSessions > 0 ? (attendedSessions / totalPossibleSessions) * 100 : 100;
            
            return { ...club, attendanceRate, reason: `${Math.round(attendanceRate)}% attendance` };
        })
        .filter(club => club.attendanceRate < threshold)
        .sort((a, b) => a.attendanceRate - b.attendanceRate);
    }, [data]);

    return (
        <Paper sx={{ p: 2, height: '100%' }}>
            <Typography variant="h6" sx={{ mb: 1 }}>Low Attendance Alerts</Typography>
            {isLoading ? <CircularProgress /> : (
                <List dense>
                    {lowAttendanceClubs.length > 0 ? (
                        lowAttendanceClubs.map(club => (
                            <Tooltip key={club.id} title={club.reason} placement="right">
                                <ListItem>
                                    <ListItemIcon>
                                        <BarChartIcon color="warning" />
                                    </ListItemIcon>
                                    <ListItemText primary={club.name} />
                                </ListItem>
                            </Tooltip>
                        ))
                    ) : (
                        <ListItem>
                            <ListItemText primary="All clubs have good attendance." />
                        </ListItem>
                    )}
                </List>
            )}
        </Paper>
    );
};

export default LowAttendanceAlerts;
