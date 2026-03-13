
import React, { useState } from 'react';
import {
    Drawer, AppBar, Toolbar, List, ListItem, ListItemIcon, ListItemText, Typography, 
    CssBaseline, Box, useTheme, useMediaQuery, IconButton, CircularProgress
} from '@mui/material';
import {
    Home as HomeIcon,
    People as PeopleIcon,
    Business as BusinessIcon,
    Assessment as AssessmentIcon,
    Payment as PaymentIcon,
    Map as MapIcon,
    AutoAwesome as AIAnalyticsIcon,
    Menu as MenuIcon
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';

import HomeTab from './tabs/HomeTab';
import ChildrenTab from './tabs/ChildrenTab';
import ClubsTab from './tabs/ClubsTab';
import AttendanceTab from './tabs/AttendanceTab';
import PaymentsTab from './tabs/PaymentsTab';
import MapTab from './tabs/MapTab';
import AIAnalyticsTab from './tabs/AIAnalyticsTab';
import { api } from '../services/api';

const drawerWidth = 240;

const DashboardPage = () => {
    const [mobileOpen, setMobileOpen] = useState(false);
    const [selectedTab, setSelectedTab] = useState('Home');
    const theme = useTheme();
    const isMobile = useMediaQuery(theme.breakpoints.down('md'));

    const { data: user, isLoading: userLoading } = useQuery({ 
        queryKey: ['user'], 
        queryFn: api.getUser 
    });

    const handleDrawerToggle = () => {
        setMobileOpen(!mobileOpen);
    };

    const menuItems = [
        { text: 'Home', icon: <HomeIcon />, component: <HomeTab />, roles: ['admin', 'teacher'] },
        { text: 'Children', icon: <PeopleIcon />, component: <ChildrenTab />, roles: ['admin', 'teacher'] },
        { text: 'Clubs', icon: <BusinessIcon />, component: <ClubsTab />, roles: ['admin', 'teacher'] },
        { text: 'Attendance', icon: <AssessmentIcon />, component: <AttendanceTab />, roles: ['admin', 'teacher'] },
        { text: 'Payments', icon: <PaymentIcon />, component: <PaymentsTab />, roles: ['admin'] },
        { text: 'Map', icon: <MapIcon />, component: <MapTab />, roles: ['admin'] },
        { text: 'AI Analytics', icon: <AIAnalyticsIcon />, component: <AIAnalyticsTab />, roles: ['admin'] },
    ];

    if (userLoading) {
        return <CircularProgress />
    }

    const availableMenuItems = menuItems.filter(item => item.roles.includes(user?.role));

    const drawerContent = (
        <List>
            {availableMenuItems.map((item) => (
                <ListItem button key={item.text} onClick={() => setSelectedTab(item.text)} selected={selectedTab === item.text}>
                    <ListItemIcon>{item.icon}</ListItemIcon>
                    <ListItemText primary={item.text} />
                </ListItem>
            ))}
        </List>
    );

    const renderContent = () => {
        const selected = availableMenuItems.find(item => item.text === selectedTab);
        return selected ? selected.component : <HomeTab />;
    }

    return (
        <Box sx={{ display: 'flex' }}>
            <CssBaseline />
            <AppBar
                position="fixed"
                sx={{ 
                    width: { md: `calc(100% - ${drawerWidth}px)` },
                    ml: { md: `${drawerWidth}px` },
                }}
            >
                <Toolbar>
                    <IconButton
                        color="inherit"
                        aria-label="open drawer"
                        edge="start"
                        onClick={handleDrawerToggle}
                        sx={{ mr: 2, display: { md: 'none' } }}
                    >
                        <MenuIcon />
                    </IconButton>
                    <Typography variant="h6" noWrap component="div">
                        Kindergarten Management Dashboard
                    </Typography>
                </Toolbar>
            </AppBar>

            <Box
                component="nav"
                sx={{ width: { md: drawerWidth }, flexShrink: { md: 0 } }}
                aria-label="mailbox folders"
            >
                <Drawer
                    variant={isMobile ? 'temporary' : 'permanent'}
                    open={isMobile ? mobileOpen : true}
                    onClose={handleDrawerToggle}
                    ModalProps={{ keepMounted: true }}
                    sx={{
                        '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
                    }}
                >
                    <Toolbar />
                    {drawerContent}
                </Drawer>
            </Box>

            <Box
                component="main"
                sx={{ flexGrow: 1, p: 3, width: { md: `calc(100% - ${drawerWidth}px)` } }}
            >
                <Toolbar /> 
                {renderContent()}
            </Box>
        </Box>
    );
}

export default DashboardPage;
