
import React, { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useCart } from "../../context/cart-context";
import "./navbar.css";
import logo from "../../assets/images/logo.png";

function Navbar() {
  const navigate = useNavigate();
  const { cartCount, wishlist } = useCart();

  const [isProfileOpen, setIsProfileOpen] = useState(false);

  const isLoggedIn = localStorage.getItem("isLoggedIn") === "true";

  const handleLogout = () => {
    localStorage.removeItem("isLoggedIn");
    localStorage.removeItem("userRole");
    setIsProfileOpen(false);
    navigate("/login");
    window.location.reload();
  };

  return (
    <nav className="navbar">

      {/* Logo */}
      <div className="navbar-logo">
        <img src={logo} alt="IndiaEatZ Logo" className="logo-image" />
      </div>

      {/* Navigation Links */}
      <div className="navbar-links">
        <Link to="/">Home</Link>
        <Link to="/about">About</Link>
        <Link to="/menu">Menu</Link>
        <Link to="/contact">Contact</Link>

        {isLoggedIn && (
          <>
            <Link to="/order-history">My Orders</Link>

            <Link to="/wishlist" className="wishlist-nav-link">
              ❤️ Wishlist

              {wishlist.length > 0 && (
                <span className="wishlist-count-badge">
                  {wishlist.length}
                </span>
              )}
            </Link>
          </>
        )}
      </div>

      {/* Navbar Actions */}
      <div className="navbar-actions">

        {/* Search */}
        <input
          type="text"
          placeholder="Search delicious food..."
          className="search-bar"
        />

        {/* Cart */}
        <button
          className="cart-btn"
          onClick={() => navigate("/cart")}
          aria-label={`Shopping cart with ${cartCount} items`}
        >
          🛒

          {cartCount > 0 && (
            <span className="cart-count-badge">
              {cartCount}
            </span>
          )}
        </button>

        {/* Login and Register */}
        {!isLoggedIn && (
          <>
            <button
              className="login-btn"
              onClick={() => navigate("/login")}
            >
              Login
            </button>

            <button
              className="register-btn"
              onClick={() => navigate("/register")}
            >
              Register
            </button>
          </>
        )}

        {/* Profile */}
        {isLoggedIn && (
          <div className="profile-container">

            <button
              className="profile-btn"
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              aria-label="User profile"
              aria-expanded={isProfileOpen}
            >
              👤
            </button>

            {isProfileOpen && (
              <div className="profile-dropdown">

                <Link
                  to="/profile"
                  onClick={() => setIsProfileOpen(false)}
                >
                  My Profile
                </Link>

                <Link
                  to="/order-history"
                  onClick={() => setIsProfileOpen(false)}
                >
                  My Orders
                </Link>

                <Link
                  to="/wishlist"
                  onClick={() => setIsProfileOpen(false)}
                >
                  Wishlist
                </Link>

                <button onClick={handleLogout}>
                  Logout
                </button>

              </div>
            )}

          </div>
        )}

      </div>
    </nav>
  );
}

export default Navbar;
