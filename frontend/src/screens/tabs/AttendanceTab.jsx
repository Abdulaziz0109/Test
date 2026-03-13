
import React, { useState } from 'react';
import { Box, Typography, CircularProgress, Tabs, Tab } from '@mui/material';
import { DataGrid } from '@mui/x-data-grid';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const fetchAttendanceData = async () => {
    const [attendance, children, clubs] = await Promise.all([
        api.getAttendance(),
        api.getChildren(),
        api.getClubs(),
    ]);
    return { attendance, children, clubs };
};

const AttendanceTab = () => {
    const [selectedClub, setSelectedClub] = useState(null);

    const { data, isLoading } = useQuery({
        queryKey: ['attendancePageData'],
        queryFn: fetchAttendanceData,
    });

    const handleClubChange = (event, newValue) => {
        setSelectedClub(newValue);
    };

    if (isLoading) return <CircularProgress />;

    const { attendance, children, clubs } = data;

    const attendanceWithNames = attendance.map(att => {
        const child = children.find(c => c.id === att.child_id);
        const club = clubs.find(c => c.id === att.club_id);
        return {
            ...att,
            childName: child ? child.name : 'N/A',
            clubName: club ? club.name : 'N/A',
        };
    });

    const filteredAttendance = selectedClub
        ? attendanceWithNames.filter(att => att.club_id === selectedClub)
        : attendanceWithNames;

    const columns = [
        { field: 'id', headerName: 'ID', width: 70 },
        { field: 'date', headerName: 'Date', width: 150 },
        { field: 'childName', headerName: 'Child Name', width: 200 },
        { field: 'clubName', headerName: 'Club', width: 180 },
        { field: 'status', headerName: 'Status', width: 120, renderCell: (params) => (
            <Typography color={params.value === 'present' ? 'green' : 'red'}>
                {params.value}
            </Typography>
        )},
    ];

    return (
        <Box sx={{ p: 3, height: 'calc(100% - 48px)' }}>
            <Typography variant="h4" component="h1" sx={{ mb: 2 }}>
                Attendance Records
            </Typography>

            <Tabs
                value={selectedClub}
                onChange={handleClubChange}
                variant="scrollable"
                scrollButtons="auto"
                aria-label="club filter tabs"
                sx={{ mb: 3 }}
            >
                <Tab label="All Clubs" value={null} />
                {clubs?.map(club => (
                    <Tab key={club.id} label={club.name} value={club.id} />
                ))}
            </Tabs>

            <Box sx={{ height: 'calc(100% - 100px)', width: '100%' }}>
                <DataGrid
                    rows={filteredAttendance}
                    columns={columns}
                    pageSize={10}
                    rowsPerPageOptions={[10]}
                />
            </Box>
        </Box>
    );
};

export default AttendanceTab;
