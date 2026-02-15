import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("3D Stress Analysis with Mohr Circles")

sx  = st.number_input("σx", value=80.0)
sy  = st.number_input("σy", value=20.0)
sz  = st.number_input("σz", value=10.0)
txy = st.number_input("τxy", value=30.0)
tyz = st.number_input("τyz", value=15.0)
txz = st.number_input("τxz", value=5.0)

if st.button("Calculate"):

    sigma = np.array([
        [sx,  txy, txz],
        [txy, sy,  tyz],
        [txz, tyz, sz ]
    ])

    eigvals, _ = np.linalg.eig(sigma)
    eigvals = np.sort(eigvals)[::-1]

    s1, s2, s3 = eigvals

    st.write("### Principal Stresses")
    st.write("σ1 =", s1)
    st.write("σ2 =", s2)
    st.write("σ3 =", s3)

    st.write("### Maximum Shear Stress")
    st.write("τmax =", (s1 - s3)/2)

    # ---------- MOHR CIRCLE ----------
    theta = np.linspace(0, 2*np.pi, 300)

    def circle(si, sj):
        center = (si + sj) / 2
        radius = abs(si - sj) / 2
        x = center + radius * np.cos(theta)
        y = radius * np.sin(theta)
        return x, y

    fig, ax = plt.subplots()

    x12, y12 = circle(s1, s2)
    x23, y23 = circle(s2, s3)
    x13, y13 = circle(s1, s3)

    ax.plot(x12, y12)
    ax.plot(x23, y23)
    ax.plot(x13, y13)

    ax.set_xlabel("Normal Stress (σ)")
    ax.set_ylabel("Shear Stress (τ)")
    ax.axhline(0)
    ax.axvline(0)
    ax.set_aspect('equal')

    st.pyplot(fig)

