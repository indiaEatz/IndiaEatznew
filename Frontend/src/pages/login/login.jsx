
import React, { useState } from "react";
import { Link } from "react-router-dom";
import "./login.css";
import { loginSchema } from "../../utils/schemas";
import { useFormik } from "formik";

const initialValues = {
  email: "",
  password: "",
};

function Login() {
  const [alertData, setAlertData] = useState(null);

  const formik = useFormik({
    initialValues: initialValues,
    validationSchema: loginSchema,

    onSubmit: async (values) => {

      console.log("Login details:", values);

      // Demo condition for testing failed login
      if (values.email.toLowerCase().includes("fail")) {
        setAlertData({
          type: "error",
          title: "Login Failed!",
          message: "Invalid email or password. Please try again.",
        });
      } else {
        setAlertData({
          type: "success",
          title: "Login Successful!",
          message: "Welcome back to IndiaEatz!",
        });
      }
    },
  });

  // Handle both valid and invalid form submissions
  const handleLoginSubmit = async (event) => {
    event.preventDefault();

    const errors = await formik.validateForm();

    if (Object.keys(errors).length > 0) {

      formik.setTouched({
        email: true,
        password: true,
      });

      setAlertData({
        type: "error",
        title: "Login Failed!",
        message: "Please enter a valid email and password.",
      });

      return;
    }

    formik.handleSubmit(event);
  };

  return (
    <div className="login-page">

      {/* CUSTOM ALERT POPUP */}
      {alertData && (
        <div className="custom-alert-overlay">
          <div className="custom-alert">

            <div className={`alert-icon ${alertData.type}`}>
              {alertData.type === "success" ? "✓" : "✕"}
            </div>

            <h2>{alertData.title}</h2>

            <p>{alertData.message}</p>

            <button
              type="button"
              className="alert-ok-btn"
              onClick={() => setAlertData(null)}
            >
              OK
            </button>

          </div>
        </div>
      )}

      <div className="login-card">

        <div className="login-logo">
          <h1>India<span>Eatz</span></h1>
          <p>Welcome Back!</p>
        </div>

        <h2>Login to Your Account</h2>

        <p className="login-description">
          Enjoy delicious food with IndiaEatz.
        </p>

        <form onSubmit={handleLoginSubmit} noValidate>

          {/* Email Field */}
          <div className="login-input-group">

            <label htmlFor="email">Email Address</label>

            <input
              type="email"
              placeholder="Enter your email"
              name="email"
              id="email"
              value={formik.values.email}
              onChange={formik.handleChange}
              onBlur={formik.handleBlur}
            />

            {formik.touched.email && formik.errors.email && (
              <p className="error">
                {formik.errors.email}
              </p>
            )}

          </div>

          {/* Password Field */}
          <div className="login-input-group">

            <label htmlFor="password">Password</label>

            <input
              type="password"
              placeholder="Enter your password"
              name="password"
              id="password"
              value={formik.values.password}
              onChange={formik.handleChange}
              onBlur={formik.handleBlur}
            />

            {formik.touched.password && formik.errors.password && (
              <p className="error">
                {formik.errors.password}
              </p>
            )}

          </div>

          {/* Remember Me and Forgot Password */}
          <div className="login-options">

            <label>
              <input type="checkbox" />
              Remember me
            </label>

            <a href="#forgot-password">
              Forgot Password?
            </a>

          </div>

          {/* Login Button */}
          <button type="submit" className="login-btn">
            Login
          </button>

        </form>

        {/* Register Link */}
        <div className="login-register-link">
          Don't have an account?
          <Link to="/register"> Register Now</Link>
        </div>

      </div>

    </div>
  );
}

export default Login;
