
import React, { useState, useEffect } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import {
  Box,
  List,
  ListItem,
  ListItemText,
  Typography,
  Button,
  CircularProgress,
  Paper,
  ButtonGroup,
  Alert
} from '@mui/material';

// MOCK API: Fetch attendance data for a club on a specific date
// Mimics GET /attendance/club/{id}/today
const fetchAttendanceData = async ({ queryKey }) => {
  const [_key, { clubId, date }] = queryKey;
  console.log(`Fetching attendance for club ${clubId} on ${date.toDateString()}`);

  // Mock data: list of children in a club
  const childrenInClub = [
    { id: 1, name: 'Ali Valiyev' },
    { id: 2, name: 'Zarina Karimova' },
    { id: 6, name: 'Madina Aliyeva' },
    { id: 10, name: 'Sardor Ismoilov' },
    { id: 12, name: 'Gulnora Saidova' },
  ];

  // Simulate fetching existing attendance records
  // Some might be present, some absent, some not yet marked
  const attendanceRecords = [
    { child_id: 1, status: 'present' },
    { child_id: 6, status: 'absent' },
    // Child 2, 10, 12 are not marked yet
  ];

  // Combine children data with their attendance status
  const combinedData = childrenInClub.map(child => {
    const record = attendanceRecords.find(r => r.child_id === child.id);
    return {
      child_id: child.id,
      name: child.name,
      status: record ? record.status : null, // null means not marked
    };
  });

  return new Promise(res => setTimeout(() => res(combinedData), 800));
};

// MOCK API: Save attendance data
// Mimics POST /attendance/bulk
const saveAttendance = async (attendanceData) => {
  console.log("Saving attendance data:", attendanceData);
  return new Promise(res => setTimeout(() => res({ success: true, ...attendanceData }), 500));
};

const AttendanceSheet = ({ clubId, date }) => {
  const queryClient = useQueryClient();
  const [attendance, setAttendance] = useState([]);

  const { data, isLoading, isError, error } = useQuery({
    queryKey: ['attendance', { clubId, date }],
    queryFn: fetchAttendanceData,
    enabled: !!clubId, // Only run query if clubId is selected
  });

  const { mutate, isPending, isSuccess } = useMutation({
      mutationFn: saveAttendance,
      onSuccess: () => {
          // Invalidate the query to refetch fresh data after saving
          queryClient.invalidateQueries(['attendance', { clubId, date }]);
      }
  });

  useEffect(() => {
    if (data) {
      setAttendance(data);
    }
  }, [data]);

  const handleStatusChange = (childId, status) => {
    setAttendance(currentAttendance =>
      currentAttendance.map(item =>
        item.child_id === childId ? { ...item, status } : item
      )
    );
  };

  const handleSave = () => {
      const payload = {
          club_id: clubId,
          date: date.toISOString().split('T')[0], // format as YYYY-MM-DD
          records: attendance
            .filter(a => a.status !== null) // Only send marked records
            .map(({ child_id, status }) => ({ child_id, status }))
      }
      mutate(payload);
  }

  if (!clubId) return null; // Don't render if no club is selected
  if (isLoading) return <Box sx={{ display: 'flex', justifyContent: 'center', p: 4 }}><CircularProgress /></Box>;
  if (isError) return <Typography color="error">Error: {error.message}</Typography>;

  return (
    <Paper sx={{ p: 2 }}>
      <Typography variant="h6" sx={{ mb: 2 }}>
        Attendance for {new Intl.DateTimeFormat('en-US', { dateStyle: 'full' }).format(date)}
      </Typography>
      <List>
        {attendance.map(item => (
          <ListItem key={item.child_id} divider>
            <ListItemText primary={item.name} />
            <ButtonGroup variant="outlined" aria-label="attendance actions">
              <Button 
                color={item.status === 'present' ? 'success' : 'inherit'}
                onClick={() => handleStatusChange(item.child_id, 'present')}
              >
                Present
              </Button>
              <Button 
                color={item.status === 'absent' ? 'error' : 'inherit'}
                onClick={() => handleStatusChange(item.child_id, 'absent')}
              >
                Absent
              </Button>
            </ButtonGroup>
          </ListItem>
        ))}
      </List>
      <Box sx={{ mt: 2, display: 'flex', justifyContent: 'flex-end', alignItems: 'center' }}>
        {isSuccess && <Alert severity="success" sx={{mr: 2}}>Attendance saved!</Alert>}
        <Button 
            variant="contained" 
            onClick={handleSave}
            disabled={isPending}
        >
          {isPending ? 'Saving...' : 'Save Attendance'}
        </Button>
      </Box>
    </Paper>
  );
};

export default AttendanceSheet;
