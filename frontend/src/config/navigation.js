
// Foydalanuvchi rollariga qarab qaysi menyu va sahifalar ko'rinishini belgilovchi konfiguratsiya.
// Bu manifestdagi NAV_BY_ROLE talabiga to'liq mos keladi.

export const NAV_BY_ROLE = {
  parent: [
    { path: '/', label: 'Asosiy' },
    { path: '/my-children', label: 'Farzandlarim' },
    { path: '/marketplace', label: 'Xizmatlar' },
    { path: '/payments', label: 'To\'lovlar' },
    { path: '/profile', label: 'Profil' },
  ],
  teacher: [
    { path: '/', label: 'Asosiy' },
    { path: '/attendance', label: 'Davomat' },
    { path: '/my-groups', label: 'Guruhlarim' },
    { path: '/profile', label: 'Profil' },
  ],
  director: [
    { path: '/', label: 'Dashboard' },
    { path: '/children', label: 'Bolalar' },
    { path: '/teachers', label: 'O\'qituvchilar' },
    { path: '/groups', label: 'Guruhlar' },
    { path: '/clubs', label: 'To\'garaklar' },
    { path: '/finances', label: 'Moliya' },
  ],
  admin: [
    { path: '/', label: 'Dashboard' },
    { path: '/districts', label: 'Tumanlar' },
    { path: '/kindergartens', label: 'Bog\'chalar' },
    { path: '/users', label: 'Foydalanuvchilar' },
    { path: '/services', label: 'Marketplace' },
  ],
  boshliq: [
    { path: '/', label: 'Umumiy Dashboard' },
    { path: '/map', label: 'Xarita' },
    { path: '/reports', label: 'Hisobotlar' },
    { path: '/kindergartens', label: 'Bog\'chalar' },
  ],
  iqtisodchi: [
    { path: '/finances', label: 'Moliya' },
    { path: '/debtors', label: 'Qarzdorlar' },
    { path: '/reports', label: 'Hisobotlar' },
  ],
  // Agar foydalanuvchida bir nechta rol bo'lsa, ularning birlashmasi ko'rsatiladi.
  // Bu mantiqni keyinroq AppContext'da qilamiz.
};
