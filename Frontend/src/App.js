import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import ScrollToTop from "./ScrollToTop";
import Navbar from "./components/navbar/navbar";

import Home from "./pages/home/home";
import { About } from "./pages/about/about";
import Product from "./pages/product/product";
import { Contact } from "./pages/contact/contact";
import Login from "./pages/login/login";
import Register from "./pages/register/register";

import CartDetail from "./pages/cart-detail/cart-detail";
import Cart from "./pages/cart/cart";
import Checkout from "./pages/checkout/checkout";

import OrderHistory from "./pages/order-history/order-history";
import OrderDetails from "./pages/order-details/order-details";
import Wishlist from "./pages/wishlist/wishlist";

import Footer from "./components/footer/footer";

import { CartProvider } from "./context/cart-context";

function App() {
  return (
    <CartProvider>
      <BrowserRouter>
        <ScrollToTop />

        <Navbar />

        <Routes>
          <Route path="/" element={<Home />} />

          <Route path="/about" element={<About />} />

          <Route path="/menu" element={<Product />} />

          <Route path="/contact" element={<Contact />} />

          <Route path="/login" element={<Login />} />

          <Route path="/register" element={<Register />} />

          {/* Individual Product Details */}
          <Route
            path="/cart-detail"
            element={<CartDetail />}
          />

          {/* Shopping Cart */}
          <Route path="/cart" element={<Cart />} />

          {/* Checkout */}
          <Route path="/checkout" element={<Checkout />} />

          {/* Order History */}
          <Route
            path="/order-history"
            element={<OrderHistory />}
          />

          <Route
            path="/order-details/:id"
            element={<OrderDetails />}
          />

          {/* Wishlist */}
          <Route path="/wishlist" element={<Wishlist />} />

        </Routes>

        <Footer />
      </BrowserRouter>
    </CartProvider>
  );
}

export default App;