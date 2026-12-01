import React, { useState } from "react";
import Header from "../Header/Header";
import "./Register.css";

const Register = () => {
  const [userName, setUserName] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const register = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("/djangoapp/register", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          userName,
          firstName,
          lastName,
          email,
          password
        })
      });

      const data = await response.json();

      if (response.ok && data.status === "Registered") {
        alert("Registration successful!");
        window.location.href = "/login";
      } else {
        alert(data.status || "Registration failed");
      }
    } catch (error) {
      alert("Unable to connect to the server");
    }
  };

  return (
    <div>
      <Header />
      <form className="register_container" onSubmit={register}>
        <h1 className="text-center">Sign Up</h1>

        <div className="inputs">
          <input className="input_field" type="text"
            placeholder="Username" required
            onChange={(e) => setUserName(e.target.value)} />

          <input className="input_field" type="text"
            placeholder="First Name" required
            onChange={(e) => setFirstName(e.target.value)} />

          <input className="input_field" type="text"
            placeholder="Last Name" required
            onChange={(e) => setLastName(e.target.value)} />

          <input className="input_field" type="email"
            placeholder="Email" required
            onChange={(e) => setEmail(e.target.value)} />

          <input className="input_field" type="password"
            placeholder="Password" required
            onChange={(e) => setPassword(e.target.value)} />
        </div>

        <div className="submit_panel">
          <button className="submit" type="submit">
            Register
          </button>
        </div>
      </form>
    </div>
  );
};

export default Register;
