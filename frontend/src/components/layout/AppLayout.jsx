
import React, { useState } from 'react';
import { Outlet, Link as RouterLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import { NAV_BY_ROLE } from '../../config/navigation';
import {
    AppBar,
    Box,
    CssBaseline,
    Drawer,
    IconButton,
    List,
    ListItem,
    ListItemButton,
    ListItemIcon,
    ListItemText,
    Toolbar,
    Typography,
    Button
} from '@mui/material';
import MenuIcon from '@mui/icons-material/Menu';
import HomeIcon from '@mui/icons-material/Home'; // Misol uchun ikonka

const drawerWidth = 240;

function AppLayout() {
    const { user, role, logout } = useAuth();
    const navigate = useNavigate();
    const [mobileOpen, setMobileOpen] = useState(false);

    const handleDrawerToggle = () => {
        setMobileOpen(!mobileOpen);
    };

    const handleLogout = () => {
        logout();
        navigate('/login'); // Chiqishdan so'ng login sahifasiga o'tish
    };

    // Foydalanuvchi roli uchun navigatsiya menyusini olamiz
    const navigationLinks = NAV_BY_ROLE[role] || [];

    const drawer = (
        <div>
            <Toolbar />
            <List>
                {navigationLinks.map((link) => (
                    <ListItem key={link.path} disablePadding>
                        <ListItemButton component={RouterLink} to={link.path}>
                            <ListItemIcon>
                                <HomeIcon /> {/* Keyinchalik har bir menyu uchun alohida ikonka qo'yamiz */}
                            </ListItemIcon>
                            <ListItemText primary={link.label} />
                        </ListItemButton>
                    </ListItem>
                ))}
            </List>
        </div>
    );

    return (
        <Box sx={{ display: 'flex' }}>
            <CssBaseline />
            <AppBar
                position="fixed"
                sx={{ zIndex: (theme) => theme.zIndex.drawer + 1 }}
            >
                <Toolbar>
                    <IconButton
                        color="inherit"
                        aria-label="open drawer"
                        edge="start"
                        onClick={handleDrawerToggle}
                        sx={{ mr: 2, display: { sm: 'none' } }}
                    >
                        <MenuIcon />
                    </IconButton>
                    <Typography variant="h6" noWrap component="div" sx={{ flexGrow: 1 }}>
                        {/* Bu yerga sahifa sarlavhasi keladi */}
                        Kindergarten Platform
                    </Typography>
                    <Typography sx={{ mr: 2 }}>{user?.full_name}</Typography>
                    <Button color="inherit" onClick={handleLogout}>Chiqish</Button>
                </Toolbar>
            </AppBar>
            <Box
                component="nav"
                sx={{ width: { sm: drawerWidth }, flexShrink: { sm: 0 } }}
            >
                {/* Mobil uchun vaqtinchalik Drawer */}
                <Drawer
                    variant="temporary"
                    open={mobileOpen}
                    onClose={handleDrawerToggle}
                    ModalProps={{ keepMounted: true }}
                    sx={{
                        display: { xs: 'block', sm: 'none' },
                        '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
                    }}
                >
                    {drawer}
                </Drawer>
                {/* Desktop uchun doimiy Drawer */}
                <Drawer
                    variant="permanent"
                    sx={{
                        display: { xs: 'none', sm: 'block' },
                        '& .MuiDrawer-paper': { boxSizing: 'border-box', width: drawerWidth },
                    }}
                    open
                >
                    {drawer}
                </Drawer>
            </Box>
            <Box
                component="main"
                sx={{ flexGrow: 1, p: 3, width: { sm: `calc(100% - ${drawerWidth}px)` } }}
            >
                <Toolbar /> 
                {/* Asosiy sahifa kontenti shu yerda ko'rinadi */}
                <Outlet />
            </Box>
        </Box>
    );
}

export default AppLayout;
