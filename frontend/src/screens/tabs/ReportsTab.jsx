
import React from 'react';
import { Box, Grid, Typography } from '@mui/material';
import MonthlyRevenueChart from '../../components/reports/MonthlyRevenueChart';
import ClubPopularityChart from '../../components/reports/ClubPopularityChart';
import AttendanceRateChart from '../../components/reports/AttendanceRateChart';

const ReportsTab = () => {
  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
        Reports Dashboard
      </Typography>

      <Grid container spacing={3}>
        {/* Row 1 */}
        <Grid item xs={12} md={8}>
          <MonthlyRevenueChart />
        </Grid>
        <Grid item xs={12} md={4}>
          <ClubPopularityChart />
        </Grid>

        {/* Row 2 */}
        <Grid item xs={12}>
          <AttendanceRateChart />
        </Grid>

        {/* Placeholder for future chart */}
        {/* <Grid item xs={12} md={6}>
           <Paper sx={{ p: 2, height: 300, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <Typography>Kindergarten Comparison Chart</Typography>
            </Paper>
        </Grid> */}
      </Grid>
    </Box>
  );
};

export default ReportsTab;
