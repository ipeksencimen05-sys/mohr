import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="3D Stress Analysis", layout="centered")

st.title("3D Stress Analysis with Mohr Circles")

st.write("Enter stress components (MPa)")

# ---------------- INPUTS ----------------
sx  = st.number_input("σx", value=80.0)
sy  = st.number_input("σy", value=20.0)
sz  = st.number_input("σz", value=10.0)
txy = st.number_input("τxy", value=30.0)
tyz = st.number_input("τyz", value=15.0)
txz = st.number_input("τxz", value=5.0)

# ---------------- CALCULATION ----------------
if st.button("Calculate"):

    # Stress tensor
    sigma = np.array([
        [sx,  txy, txz],
        [txy, sy,  tyz],
        [txz, tyz, sz ]
    ])

    # Eigenvalues & eigenvectors
    eigvals, eigvecs = np.linalg.eig(sigma)

    # Sort descending
    idx = np.argsort(eigvals)[::-1]
    eigvals = eigvals[idx]
    eigvecs = eigvecs[:, idx]

    s1, s2, s3 = eigvals
    tau_max = (s1 - s3) / 2

    # ---------------- RESULTS ----------------
    st.subheader("Principal Stresses (MPa)")
    st.write(f"σ1 = {s1:.4f}")
    st.write(f"σ2 = {s2:.4f}")
    st.write(f"σ3 = {s3:.4f}")

    st.subheader("Maximum Shear Stress (MPa)")
    st.write(f"τmax = {tau_max:.4f}")

    # Compression info
    if np.any(eigvals < 0):
        st.warning("Compressive principal stress detected.")

    # ---------------- Principal Directions ----------------
    st.subheader("Principal Directions (Direction Cosines)")
    for i in range(3):
        n = eigvecs[:, i]
        st.write(f"Direction {i+1}: nx={n[0]:.4f}, ny={n[1]:.4f}, nz={n[2]:.4f}")

    # ---------------- Maximum Shear Plane Normals ----------------
    e1 = eigvecs[:, 0]   # σ1 direction
    e3 = eigvecs[:, 2]   # σ3 direction

    n_plus  = (e1 + e3) / np.sqrt(2)
    n_minus = (e1 - e3) / np.sqrt(2)

    st.subheader("Maximum Shear Plane Normals")

    st.write("Plane 1 normal:")
    st.write(f"nx={n_plus[0]:.4f}, ny={n_plus[1]:.4f}, nz={n_plus[2]:.4f}")

    st.write("Plane 2 normal:")
    st.write(f"nx={n_minus[0]:.4f}, ny={n_minus[1]:.4f}, nz={n_minus[2]:.4f}")

    # ---------------- 3D MOHR CIRCLES ----------------
    st.subheader("3D Mohr Circles")

    theta = np.linspace(0, 2*np.pi, 300)

    def mohr_circle(si, sj):
        center = (si + sj) / 2
        radius = abs(si - sj) / 2
        x = center + radius * np.cos(theta)
        y = radius * np.sin(theta)
        return x, y

    fig, ax = plt.subplots()

    x12, y12 = mohr_circle(s1, s2)
    x23, y23 = mohr_circle(s2, s3)
    x13, y13 = mohr_circle(s1, s3)

    ax.plot(x12, y12, label="σ1-σ2")
    ax.plot(x23, y23, label="σ2-σ3")
    ax.plot(x13, y13, label="σ1-σ3")

    ax.set_xlabel("Normal Stress (σ)")
    ax.set_ylabel("Shear Stress (τ)")
    ax.axhline(0)
    ax.axvline(0)
    ax.legend()
    ax.set_aspect('equal')

    st.pyplot(fig)

