import React from "react";
import "./footer.css";

import {
  FaLinkedinIn,
  FaInstagram,
  FaYoutube,
  FaFacebookF,
  FaApple,
  FaGooglePlay
} from "react-icons/fa";

import { FaXTwitter } from "react-icons/fa6";

const Footer = () => {
  return (
    <footer className="footer">

      <div className="footer-container">

        {/* Logo */}
        <div className="footer-logo">
          IndiaEatZ
        </div>

        {/* Footer Columns */}
        <div className="footer-columns">

          {/* IndiaEatZ */}
          <div className="footer-column">
            <h3>IndiaEatZ</h3>
            <ul>
              <li><a href="/">Home</a></li>
              <li><a href="/restaurants">Restaurants</a></li>
              <li><a href="/offers">Offers</a></li>
              <li><a href="/about">About Us</a></li>
            </ul>
          </div>

          {/* Restaurants */}
          <div className="footer-column">
            <h3>For Restaurants</h3>
            <ul>
              <li><a href="/seller/register">Partner With Us</a></li>
              <li><a href="/seller/login">Seller Login</a></li>
              <li><a href="/seller/dashboard">Restaurant Dashboard</a></li>
              <li><a href="/restaurant-support">Restaurant Support</a></li>
            </ul>
          </div>

          {/* Delivery Partners */}
          <div className="footer-column">
            <h3>For Delivery Partners</h3>
            <ul>
              <li><a href="/delivery/register">Partner With Us</a></li>
              <li><a href="/delivery/login">Delivery Login</a></li>
              <li><a href="/delivery/support">Help & Support</a></li>
            </ul>
          </div>

          {/* Learn More */}
          <div className="footer-column">
            <h3>Learn More</h3>
            <ul>
              <li><a href="/privacy">Privacy</a></li>
              <li><a href="/security">Security</a></li>
              <li><a href="/terms">Terms of Service</a></li>
              <li><a href="/help">Help & Support</a></li>
              <li><a href="/report">Report a Fraud</a></li>
              <li><a href="/blog">Blog</a></li>
            </ul>
          </div>

          {/* Social Links */}
          <div className="footer-column social-column">
            <h3>Social Links</h3>

            <div className="social-links">
              <a href="https://linkedin.com" aria-label="LinkedIn">
                <FaLinkedinIn />
              </a>

              <a href="https://instagram.com" aria-label="Instagram">
                <FaInstagram />
              </a>

              <a href="https://youtube.com" aria-label="YouTube">
                <FaYoutube />
              </a>

              <a href="https://facebook.com" aria-label="Facebook">
                <FaFacebookF />
              </a>

              <a href="https://x.com" aria-label="X">
                <FaXTwitter />
              </a>
            </div>

            {/* App Store */}
            <div className="store-button">
              <FaApple className="store-icon" />
              <span>
                <small>Download on the</small>
                App Store
              </span>
            </div>

            {/* Google Play */}
            <div className="store-button">
              <FaGooglePlay className="play-icon" />
              <span>
                <small>GET IT ON</small>
                Google Play
              </span>
            </div>

          </div>

        </div>

        {/* Bottom Footer */}
        <div className="footer-bottom">

          <p>
            By continuing past this page, you agree to our
            Terms of Service, Cookie Policy, Privacy Policy
            and Content Policies. All trademarks are properties
            of their respective owners.
            <br />
            © 2026 IndiaEatZ. All rights reserved.
          </p>

        </div>

      </div>

    </footer>
  );
};

export default Footer;