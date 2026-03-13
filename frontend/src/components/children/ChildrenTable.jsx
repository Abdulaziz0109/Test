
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
} from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';

const fetchChildren = () => new Promise(res => setTimeout(() => res([
  { id: 1, name: 'Ali Valiyev', group: 'Sunshine Kids', kindergarten: 'Bog\'cha #1', parentPhone: '+998901234567', status: 'active' },
  { id: 2, name: 'Zarina Karimova', group: 'Little Explorers', kindergarten: 'Bog\'cha #2', parentPhone: '+998912345678', status: 'active' },
  { id: 3, name: 'Timur Ibragimov', group: 'Sunshine Kids', kindergarten: 'Bog\'cha #1', parentPhone: '+998934567890', status: 'inactive' },
  { id: 4, name: 'Lola Ahmedova', group: 'Little Explorers', kindergarten: 'Bog\'cha #2', parentPhone: '+998945678901', status: 'active' },
  { id: 5, name: 'Sardor Rahimov', group: 'Creative Minds', kindergarten: 'Bog\'cha #3', parentPhone: '+998956789012', status: 'active' },
  { id: 6, name: 'Madina Aliyeva', group: 'Sunshine Kids', kindergarten: 'Bog\'cha #1', parentPhone: '+998978901234', status: 'inactive' },
]), 1000));

const ChildrenTable = ({ searchTerm, groupFilter, statusFilter, onEdit, onDelete }) => { // Add onDelete
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(5);

  const { data: children, isLoading, isError, error } = useQuery({ queryKey: ['children'], queryFn: fetchChildren });

  const filteredChildren = useMemo(() => {
    if (!children) return [];
    return children
      .filter(child => 
        child.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        child.group.toLowerCase().includes(searchTerm.toLowerCase()) ||
        child.kindergarten.toLowerCase().includes(searchTerm.toLowerCase()) ||
        child.parentPhone.includes(searchTerm)
      )
      .filter(child => groupFilter === 'All' || child.group === groupFilter)
      .filter(child => statusFilter === 'All' || child.status === statusFilter);
  }, [children, searchTerm, groupFilter, statusFilter]);

  const paginatedChildren = useMemo(() => 
    filteredChildren.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage), 
    [filteredChildren, page, rowsPerPage]
  );

  const handleChangePage = (event, newPage) => setPage(newPage);
  const handleChangeRowsPerPage = (event) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  if (isLoading) return <Box sx={{ display: 'flex', justifyContent: 'center'}}><CircularProgress /></Box>;
  if (isError) return <Typography color="error">Error: {error.message}</Typography>;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
                <TableCell>Name</TableCell>
                <TableCell>Group</TableCell>
                <TableCell>Kindergarten</TableCell>
                <TableCell>Parent Phone</TableCell>
                <TableCell>Status</TableCell>
                <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedChildren.length > 0 ? (
              paginatedChildren.map((child) => (
                <TableRow key={child.id}>
                  <TableCell>{child.name}</TableCell>
                  <TableCell>{child.group}</TableCell>
                  <TableCell>{child.kindergarten}</TableCell>
                  <TableCell>{child.parentPhone}</TableCell>
                  <TableCell>{child.status}</TableCell>
                  <TableCell align="right">
                    <IconButton aria-label="edit" onClick={() => onEdit(child)}><EditIcon /></IconButton>
                    <IconButton aria-label="delete" onClick={() => onDelete(child.id)}> {/* Attach onDelete */} 
                      <DeleteIcon />
                    </IconButton>
                  </TableCell>
                </TableRow>
              ))
            ) : (
              <TableRow>
                <TableCell colSpan={6} align="center">No children found.</TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        rowsPerPageOptions={[5, 10, 25]}
        component="div"
        count={filteredChildren.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={handleChangePage}
        onRowsPerPageChange={handleChangeRowsPerPage}
      />
    </Paper>
  );
};

export default ChildrenTable;
