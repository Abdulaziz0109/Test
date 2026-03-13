
import React, { useState, useMemo } from 'react';
import { useQuery } from '@tanstack/react-query';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  TablePagination,
  CircularProgress,
  Typography,
  Box,
  Chip
} from '@mui/material';

// Mock data mimicking a join between payments, children, and clubs
const mockPayments = [
    { id: 1, child_name: 'Ali Valiyev', service: 'Chess Club', amount: 100000, status: 'paid', provider: 'Payme', date: '2024-05-01' },
    { id: 2, child_name: 'Zarina Karimova', service: 'Art & Craft', amount: 150000, status: 'pending', provider: 'Click', date: '2024-05-02' },
    { id: 3, child_name: 'Madina Aliyeva', service: 'Robotics', amount: 250000, status: 'paid', provider: 'Uzum', date: '2024-04-20' },
    { id: 4, child_name: 'Sardor Ismoilov', service: 'English Speaking Club', amount: 200000, status: 'cancelled', provider: 'Paynet', date: '2024-04-15' },
    { id: 5, child_name: 'Ali Valiyev', service: 'Robotics', amount: 250000, status: 'paid', provider: 'Payme', date: '2024-06-01' },
    { id: 6, child_name: 'Gulnora Saidova', service: 'Kids Yoga', amount: 120000, status: 'pending', provider: 'Click', date: '2024-06-05' },
    { id: 7, child_name: 'Zarina Karimova', service: 'Chess Club', amount: 100000, status: 'paid', provider: 'Payme', date: '2024-06-02' },
];

const fetchPayments = async () => {
  // For a parent role, the backend would automatically filter by their children
  // For an admin, it returns all payments
  return new Promise(res => setTimeout(() => res(mockPayments), 1000));
};

const getStatusChipColor = (status) => {
  switch (status) {
    case 'paid': return 'success';
    case 'pending': return 'warning';
    case 'cancelled': return 'error';
    default: return 'default';
  }
};

const PaymentsTable = ({ searchTerm, statusFilter, dateRange }) => {
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(5);

  const { data: payments, isLoading, isError, error } = useQuery({ 
    queryKey: ['payments'], 
    queryFn: fetchPayments 
  });

  const filteredPayments = useMemo(() => {
    if (!payments) return [];
    return payments.filter(p => {
      const matchesSearch = p.child_name.toLowerCase().includes(searchTerm.toLowerCase());
      const matchesStatus = statusFilter === 'All' || p.status === statusFilter;
      
      const paymentDate = new Date(p.date);
      const startDate = dateRange.startDate ? new Date(dateRange.startDate) : null;
      const endDate = dateRange.endDate ? new Date(dateRange.endDate) : null;

      if(startDate) startDate.setHours(0,0,0,0);
      if(endDate) endDate.setHours(23,59,59,999);

      const matchesDate = 
        (!startDate || paymentDate >= startDate) && 
        (!endDate || paymentDate <= endDate);

      return matchesSearch && matchesStatus && matchesDate;
    });
  }, [payments, searchTerm, statusFilter, dateRange]);

  const paginatedPayments = useMemo(() => 
    filteredPayments.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage), 
    [filteredPayments, page, rowsPerPage]
  );

  if (isLoading) return <Box sx={{ display: 'flex', justifyContent: 'center', mt: 4 }}><CircularProgress /></Box>;
  if (isError) return <Typography color="error">Error fetching payments: {error.message}</Typography>;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Child Name</TableCell>
              <TableCell>Service</TableCell>
              <TableCell>Amount</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Provider</TableCell>
              <TableCell>Date</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedPayments.length > 0 ? (
              paginatedPayments.map((p) => (
                <TableRow key={p.id}>
                  <TableCell>{p.child_name}</TableCell>
                  <TableCell>{p.service}</TableCell>
                  <TableCell>{p.amount.toLocaleString()} UZS</TableCell>
                  <TableCell>
                    <Chip label={p.status} color={getStatusChipColor(p.status)} size="small" />
                  </TableCell>
                  <TableCell>{p.provider}</TableCell>
                  <TableCell>{new Date(p.date).toLocaleDateString()}</TableCell>
                </TableRow>
              ))
            ) : (
              <TableRow>
                <TableCell colSpan={6} align="center">No matching payments found.</TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        rowsPerPageOptions={[5, 10, 25]}
        component="div"
        count={filteredPayments.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={(e, newPage) => setPage(newPage)}
        onRowsPerPageChange={(e) => {
          setRowsPerPage(parseInt(e.target.value, 10));
          setPage(0);
        }}
      />
    </Paper>
  );
};

export default PaymentsTable;
