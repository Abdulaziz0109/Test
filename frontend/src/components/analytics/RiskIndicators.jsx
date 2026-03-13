
import React, { useMemo } from 'react';
import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText, CircularProgress, Tooltip } from '@mui/material';
import { DangerousOutlined as HighRiskIcon, ReportGmailerrorred as MediumRiskIcon } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api'; // Using centralized API

// Risk calculation logic remains the same
const calculateRisk = (child, allAttendance, allPayments) => {
    const childAttendance = allAttendance.filter(a => a.child_id === child.id);
    const presentCount = childAttendance.filter(a => a.status === 'present').length;
    const totalCount = childAttendance.length;
    const attendanceRate = totalCount > 0 ? (presentCount / totalCount) * 100 : 100;

    const paymentInfo = allPayments.find(p => p.childId === child.id);
    const isPaymentOverdue = paymentInfo?.status === 'overdue';

    let risk = 'Low';
    let reasons = [];

    if (attendanceRate < 30 && isPaymentOverdue) {
        risk = 'High';
        reasons.push(`Very low attendance (${Math.round(attendanceRate)}%)`);
        reasons.push('Payment is overdue');
    } else if (attendanceRate < 50 || isPaymentOverdue) {
        risk = 'Medium';
        if (attendanceRate < 50) reasons.push(`Low attendance (${Math.round(attendanceRate)}%)`);
        if (isPaymentOverdue) reasons.push('Payment is overdue');
    }
    
    return { ...child, risk, reasons };
};

const RiskIndicators = () => {
    // Fetch all necessary data via the new analytics endpoint
    const { data, isLoading } = useQuery({ 
        queryKey: ['analyticsData'], // Use a common query key
        queryFn: api.getAnalyticsData 
    });

    const atRiskChildren = useMemo(() => {
        if (!data) return [];
        // Destructure the data object
        const { children, attendance, payments } = data;
        return children
            .map(child => calculateRisk(child, attendance, payments))
            .filter(child => child.risk === 'High' || child.risk === 'Medium')
            .sort((a, b) => (a.risk === 'High' ? -1 : 1));
    }, [data]);

    return (
        <Paper sx={{ p: 2, height: '100%' }}>
            <Typography variant="h6" sx={{ mb: 1 }}>Child At-Risk Indicators</Typography>
            {isLoading ? <CircularProgress /> : (
                <List dense>
                    {atRiskChildren.length > 0 ? (
                        atRiskChildren.map(child => (
                            <Tooltip key={child.id} title={child.reasons.join(', ')} placement="right">
                                <ListItem>
                                    <ListItemIcon>
                                        {child.risk === 'High' ? <HighRiskIcon color="error" /> : <MediumRiskIcon color="warning" />}
                                    </ListItemIcon>
                                    <ListItemText 
                                        primary={child.name}
                                        secondary={`Risk Level: ${child.risk}`}
                                    />
                                </ListItem>
                            </Tooltip>
                        ))
                    ) : (
                        <ListItem>
                            <ListItemText primary="No children identified as at-risk." />
                        </ListItem>
                    )}
                </List>
            )}
        </Paper>
    );
};

export default RiskIndicators;
