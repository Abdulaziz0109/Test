
import React, { useState, useMemo } from 'react';
import { useQuery } from '@tanstack/react-query';
import {
  Box,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  CircularProgress,
  Typography,
  IconButton,
  TablePagination,
  Chip
} from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import CloseIcon from '@mui/icons-material/Close';

// Mock data based on Pydantic `ClubOut` model
const mockClubs = [
  {
    id: 1, name: 'Chess Club', teacher: 'Magnus Carlsen', price: 100000,
    capacity: 20, current_enrollment: 15, is_active: true
  },
  {
    id: 2, name: 'Art & Craft', teacher: 'Vincent van Gogh', price: 150000,
    capacity: 15, current_enrollment: 15, is_active: true
  },
  {
    id: 3, name: 'Robotics', teacher: 'Elon Musk', price: 250000,
    capacity: 12, current_enrollment: 10, is_active: true
  },
  {
    id: 4, name: 'Kids Yoga', teacher: 'Adriene Mishler', price: 120000,
    capacity: 10, current_enrollment: 5, is_active: false
  },
  {
    id: 5, name: 'English Speaking Club', teacher: 'John Doe', price: 200000,
    capacity: 25, current_enrollment: 25, is_active: true
  },
];

const fetchClubs = () => new Promise(res => setTimeout(() => res(mockClubs), 1000));

const ClubsTable = ({ searchTerm, onEdit, onCloseClub }) => {
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(5);

  const { data: clubs, isLoading, isError, error } = useQuery({ 
    queryKey: ['clubs'], 
    queryFn: fetchClubs 
  });

  const filteredClubs = useMemo(() => {
    if (!clubs) return [];
    return clubs.filter(club =>
      club.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      club.teacher.toLowerCase().includes(searchTerm.toLowerCase())
    );
  }, [clubs, searchTerm]);

  const paginatedClubs = useMemo(() => 
    filteredClubs.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage), 
    [filteredClubs, page, rowsPerPage]
  );

  const handleChangePage = (event, newPage) => setPage(newPage);
  const handleChangeRowsPerPage = (event) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  if (isLoading) return <Box sx={{ display: 'flex', justifyContent: 'center', mt: 4 }}><CircularProgress /></Box>;
  if (isError) return <Typography color="error">Error fetching clubs: {error.message}</Typography>;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Name</TableCell>
              <TableCell>Teacher</TableCell>
              <TableCell>Price</TableCell>
              <TableCell>Capacity</TableCell>
              <TableCell>Students</TableCell>
              <TableCell>Status</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedClubs.length > 0 ? (
              paginatedClubs.map((club) => (
                <TableRow key={club.id}>
                  <TableCell>{club.name}</TableCell>
                  <TableCell>{club.teacher}</TableCell>
                  <TableCell>{club.price.toLocaleString()} UZS</TableCell>
                  <TableCell>{club.capacity}</TableCell>
                  <TableCell>{club.current_enrollment}</TableCell>
                  <TableCell>
                    <Chip 
                      label={club.is_active ? 'Active' : 'Closed'} 
                      color={club.is_active ? 'success' : 'default'} 
                      size="small"
                    />
                  </TableCell>
                  <TableCell align="right">
                    <IconButton aria-label="edit" onClick={() => onEdit(club)}><EditIcon /></IconButton>
                    <IconButton aria-label="close" onClick={() => onCloseClub(club.id)} disabled={!club.is_active}>
                      <CloseIcon />
                    </IconButton>
                  </TableCell>
                </TableRow>
              ))
            ) : (
              <TableRow>
                <TableCell colSpan={7} align="center">No clubs found.</TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        rowsPerPageOptions={[5, 10, 25]}
        component="div"
        count={filteredClubs.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={handleChangePage}
        onRowsPerPageChange={handleChangeRowsPerPage}
      />
    </Paper>
  );
};

export default ClubsTable;
