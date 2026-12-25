
import * as Yup from "yup";

// Register Validation
export const registerSchema = Yup.object({

  name: Yup.string()
    .min(2, "Name must be at least 2 characters")
    .max(25, "Name cannot exceed 25 characters")
    .required("Please enter your name"),

  email: Yup.string()
    .email("Invalid email")
    .required("Please enter your email"),

  phone: Yup.string()
    .matches(/^[0-9]{10}$/, "Phone number must be 10 digits")
    .required("Phone number is required"),

  pincode: Yup.string()
    .matches(/^[0-9]{6}$/, "Pincode must be 6 digits")
    .required("Please enter your pincode"),

  password: Yup.string()
    .min(6, "Password must be at least 6 characters")
    .required("Password is required"),

  confirmPassword: Yup.string()
    .oneOf([Yup.ref("password"), null], "Passwords must match")
    .required("Confirm Password is required"),

});


// Login Validation
export const loginSchema = Yup.object({

  email: Yup.string()
    .email("Invalid email")
    .required("Please enter your email"),

  password: Yup.string()
    .required("Please enter your password"),

});
