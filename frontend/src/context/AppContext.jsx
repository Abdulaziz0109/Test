import React, { createContext, useContext, useEffect, useState } from "react"

const API = "/api"

export const LANGUAGES = [
  { code: "uz_latin", name: "O'zbek" },
  { code: "uz_cyrillic", name: "Ўзбек" },
  { code: "ru", name: "Русский" },
  { code: "en", name: "English" },
  { code: "tr", name: "Türkçe" }
]

const AppContext = createContext()

export const useApp = () => useContext(AppContext)

export const AppProvider = ({ children }) => {

  const [phase, setPhase] = useState("splash")
  const [token, setToken] = useState(localStorage.getItem("token"))
  const [user, setUser] = useState(null)
  const [language, setLanguage] = useState("uz_latin")

  const api = async (url, options = {}) => {
    const res = await fetch(API + url, {
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {})
      },
      ...options
    })

    if (res.status === 401) {
      logout()
      return null
    }

    return res.json()
  }

  const validateToken = async () => {
    if (!token) {
      setPhase("login")
      return
    }

    try {
      const data = await api("/auth/me")

      if (!data) {
        setPhase("login")
        return
      }

      setUser(data)
      setLanguage(data.language || "uz_latin")
      setPhase("app")
    } catch {
      setPhase("login")
    }
  }

  const login = async (phone, password) => {
    const res = await fetch(API + "/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        phone,
        password
      })
    })

    const data = await res.json()

    if (data.status !== "success") {
      throw new Error("Login failed")
    }

    localStorage.setItem("token", data.token)
    setToken(data.token)
    setUser(data.user)
    setPhase("app")
  }

  const telegramLogin = async (initData) => {
    const res = await fetch(API + "/auth/telegram-login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        initData
      })
    })

    const data = await res.json()

    if (data.status !== "success") {
      setPhase("login")
      return
    }

    localStorage.setItem("token", data.token)
    setToken(data.token)
    setUser(data.user)
    setPhase("app")
  }

  const logout = () => {
    localStorage.removeItem("token")
    setToken(null)
    setUser(null)
    setPhase("login")
  }

  const changeLanguage = async (lang) => {
    await api("/auth/language", {
      method: "PATCH",
      body: JSON.stringify({ language: lang })
    })

    setLanguage(lang)
  }

  useEffect(() => {

    const tg = window.Telegram?.WebApp

    if (tg?.initData) {
      telegramLogin(tg.initData)
    } else {
      validateToken()
    }

  }, [])

  return (
    <AppContext.Provider
      value={{
        phase,
        user,
        token,
        language,
        LANGUAGES,
        login,
        logout,
        api,
        changeLanguage
      }}
    >
      {children}
    </AppContext.Provider>
  )
}