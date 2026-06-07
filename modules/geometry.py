from modules.utils import parse_math, live_render
import streamlit as st
import sympy as sp
import plotly.graph_objects as go
import numpy as np

def render_page():
    st.title("空间解析几何")
    
    x, y, z, t = sp.symbols('x y z t', real=True)
    local_dict = {'x': x, 'y': y, 'z': z, 't': t}
    
    task = st.selectbox("选择计算任务", [
        "空间平面方程",
        "空间直线方程",
        "三维空间中一点关于某个平面对称点",
        "空间直线被空间曲面所截弦长",
        "空间曲面在各个坐标平面上的投影方程",
        "平面曲线围成区域面积",
        "空间曲面自身面积"
    ])

    if task == "空间平面方程":
        st.subheader("空间平面方程")
        method = st.radio("已知条件", ["点法式 (一点和法向量)", "三点式 (不在同一直线上的三点)"])
        if method == "点法式 (一点和法向量)":
            col1, col2 = st.columns(2)
            with col1:
                st.write("已知点 $M_0(x_0, y_0, z_0)$")
                x0 = st.text_input("x0", "1")
                live_render(x0, local_dict)
                live_render(x0, local_dict)
                y0 = st.text_input("y0", "2")
                live_render(y0, local_dict)
                live_render(y0, local_dict)
                z0 = st.text_input("z0", "3")
                live_render(z0, local_dict)
                live_render(z0, local_dict)
            with col2:
                st.write("法向量 $\\vec{n}=(A, B, C)$")
                A = st.text_input("A", "4")
                live_render(A, local_dict)
                live_render(A, local_dict)
                B = st.text_input("B", "5")
                live_render(B, local_dict)
                live_render(B, local_dict)
                C = st.text_input("C", "6")
                live_render(C, local_dict)
                live_render(C, local_dict)
                
            if st.button("计算平面方程"):
                try:
                    px0, py0, pz0 = parse_math(x0, local_dict), parse_math(y0, local_dict), parse_math(z0, local_dict)
                    nA, nB, nC = parse_math(A, local_dict), parse_math(B, local_dict), parse_math(C, local_dict)
                    
                    eq = nA*(x - px0) + nB*(y - py0) + nC*(z - pz0)
                    eq_simplified = sp.simplify(eq)
                    st.latex(r"A(x-x_0) + B(y-y_0) + C(z-z_0) = 0")
                    st.latex(sp.latex(eq_simplified) + " = 0")
                    
                    # Visualization
                    st.write("3D 可视化:")
                    if nC != 0:
                        z_expr = sp.solve(eq_simplified, z)[0]
                        z_func = sp.lambdify((x, y), z_expr, "numpy")
                        x_vals = np.linspace(float(px0)-5, float(px0)+5, 20)
                        y_vals = np.linspace(float(py0)-5, float(py0)+5, 20)
                        X, Y = np.meshgrid(x_vals, y_vals)
                        Z = z_func(X, Y)
                        
                        fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, opacity=0.8)])
                        fig.add_trace(go.Scatter3d(x=[float(px0)], y=[float(py0)], z=[float(pz0)], mode='markers', marker=dict(size=5, color='red'), name='已知点'))
                        # normal vector
                        fig.add_trace(go.Scatter3d(x=[float(px0), float(px0+nA)], y=[float(py0), float(py0+nB)], z=[float(pz0), float(pz0+nC)], mode='lines+markers', line=dict(color='yellow', width=5), name='法向量'))
                        fig.update_layout(title='平面与法向量', width=700, height=500)
                        st.plotly_chart(fig)
                    else:
                        st.write("平面平行于 z 轴，暂不提供该可视化。")
                except Exception as e:
                    st.error(f"错误: {e}")
                    
        elif method == "三点式 (不在同一直线上的三点)":
            col1, col2, col3 = st.columns(3)
            with col1:
                p1x = st.text_input("M1 x", "1")
                live_render(p1x, local_dict)
                live_render(p1x, local_dict)
                p1y = st.text_input("M1 y", "0")
                live_render(p1y, local_dict)
                live_render(p1y, local_dict)
                p1z = st.text_input("M1 z", "0")
                live_render(p1z, local_dict)
                live_render(p1z, local_dict)
            with col2:
                p2x = st.text_input("M2 x", "0")
                live_render(p2x, local_dict)
                live_render(p2x, local_dict)
                p2y = st.text_input("M2 y", "1")
                live_render(p2y, local_dict)
                live_render(p2y, local_dict)
                p2z = st.text_input("M2 z", "0")
                live_render(p2z, local_dict)
                live_render(p2z, local_dict)
            with col3:
                p3x = st.text_input("M3 x", "0")
                live_render(p3x, local_dict)
                live_render(p3x, local_dict)
                p3y = st.text_input("M3 y", "0")
                live_render(p3y, local_dict)
                live_render(p3y, local_dict)
                p3z = st.text_input("M3 z", "1")
                live_render(p3z, local_dict)
                live_render(p3z, local_dict)
            
            if st.button("计算平面方程"):
                try:
                    M1 = sp.Matrix([parse_math(p1x, local_dict), parse_math(p1y, local_dict), parse_math(p1z, local_dict)])
                    M2 = sp.Matrix([parse_math(p2x, local_dict), parse_math(p2y, local_dict), parse_math(p2z, local_dict)])
                    M3 = sp.Matrix([parse_math(p3x, local_dict), parse_math(p3y, local_dict), parse_math(p3z, local_dict)])
                    
                    v1 = M2 - M1
                    v2 = M3 - M1
                    n = v1.cross(v2)
                    
                    if n.norm() == 0:
                        st.error("三点共线，无法确定唯一平面")
                    else:
                        eq = n[0]*(x - M1[0]) + n[1]*(y - M1[1]) + n[2]*(z - M1[2])
                        eq_simplified = sp.simplify(eq)
                        st.latex(r"(\vec{M_1M} \cdot (\vec{M_1M_2} \times \vec{M_1M_3})) = 0")
                        st.latex(sp.latex(eq_simplified) + " = 0")
                except Exception as e:
                    st.error(f"错误: {e}")

    elif task == "空间直线方程":
        st.subheader("空间直线方程")
        line_type = st.radio("已知条件类型", ["点向式 (已知点和方向向量)", "一般式 (两平面交线)"])
        
        if line_type == "点向式 (已知点和方向向量)":
            st.write("已知点 $M_0(x_0, y_0, z_0)$ 和方向向量 $\\vec{s}=(m, n, p)$")
            col1, col2 = st.columns(2)
            with col1:
                x0 = st.text_input("x0", "1")
                live_render(x0, local_dict)
                y0 = st.text_input("y0", "2")
                live_render(y0, local_dict)
                z0 = st.text_input("z0", "3")
                live_render(z0, local_dict)
            with col2:
                m = st.text_input("m", "2")
                live_render(m, local_dict)
                n = st.text_input("n", "0")
                live_render(n, local_dict)
                p = st.text_input("p", "-1")
                live_render(p, local_dict)
                
            if st.button("计算直线方程"):
                try:
                    px0, py0, pz0 = parse_math(x0, local_dict), parse_math(y0, local_dict), parse_math(z0, local_dict)
                    sm, sn, sp_ = parse_math(m, local_dict), parse_math(n, local_dict), parse_math(p, local_dict)
                    
                    st.write("参数方程:")
                    st.latex(r"\begin{cases} x = " + sp.latex(px0 + sm*t) + r" \\ y = " + sp.latex(py0 + sn*t) + r" \\ z = " + sp.latex(pz0 + sp_*t) + r" \end{cases}")
                    
                    st.write("对称式方程:")
                    fracs = []
                    if sm != 0: fracs.append(rf"\frac{{x - {sp.latex(px0)}}}{{{sp.latex(sm)}}}")
                    else: fracs.append(rf"x = {sp.latex(px0)}")
                    
                    if sn != 0: fracs.append(rf"\frac{{y - {sp.latex(py0)}}}{{{sp.latex(sn)}}}")
                    else: fracs.append(rf"y = {sp.latex(py0)}")
                    
                    if sp_ != 0: fracs.append(rf"\frac{{z - {sp.latex(pz0)}}}{{{sp.latex(sp_)}}}")
                    else: fracs.append(rf"z = {sp.latex(pz0)}")
                    
                    st.latex(" = ".join([f for f in fracs if "=" not in f]))
                    for f in fracs:
                        if "=" in f:
                            st.latex(f)
                            
                    # 3D visualization
                    t_vals = np.linspace(-10, 10, 100)
                    px0_f, py0_f, pz0_f = float(px0), float(py0), float(pz0)
                    sm_f, sn_f, sp_f = float(sm), float(sn), float(sp_)
                    
                    x_vals = px0_f + sm_f * t_vals
                    y_vals = py0_f + sn_f * t_vals
                    z_vals = pz0_f + sp_f * t_vals
                    
                    fig = go.Figure(data=[go.Scatter3d(x=x_vals, y=y_vals, z=z_vals, mode='lines', line=dict(color='blue', width=4), name='直线')])
                    fig.add_trace(go.Scatter3d(x=[px0_f], y=[py0_f], z=[pz0_f], mode='markers', marker=dict(size=5, color='red'), name='已知点'))
                    fig.update_layout(title='空间直线', width=700, height=500)
                    st.plotly_chart(fig)
                except Exception as e:
                    st.error(f"错误: {e}")
                    
        else:
            st.write("已知一般式：$A_1 x + B_1 y + C_1 z + D_1 = 0$ 和 $A_2 x + B_2 y + C_2 z + D_2 = 0$")
            col1, col2 = st.columns(2)
            with col1:
                st.write("平面 1")
                A1 = st.text_input("A_1", "1")
                live_render(A1, local_dict)
                B1 = st.text_input("B_1", "1")
                live_render(B1, local_dict)
                C1 = st.text_input("C_1", "-1")
                live_render(C1, local_dict)
                D1 = st.text_input("D_1", "1")
                live_render(D1, local_dict)
            with col2:
                st.write("平面 2")
                A2 = st.text_input("A_2", "2")
                live_render(A2, local_dict)
                B2 = st.text_input("B_2", "-1")
                live_render(B2, local_dict)
                C2 = st.text_input("C_2", "1")
                live_render(C2, local_dict)
                D2 = st.text_input("D_2", "-1")
                live_render(D2, local_dict)
                
            if st.button("计算直线方程"):
                try:
                    pA1, pB1, pC1, pD1 = parse_math(A1, local_dict), parse_math(B1, local_dict), parse_math(C1, local_dict), parse_math(D1, local_dict)
                    pA2, pB2, pC2, pD2 = parse_math(A2, local_dict), parse_math(B2, local_dict), parse_math(C2, local_dict), parse_math(D2, local_dict)
                    
                    # 方向向量 s = n1 x n2
                    sm = pB1 * pC2 - pC1 * pB2
                    sn = pC1 * pA2 - pA1 * pC2
                    sp_ = pA1 * pB2 - pB1 * pA2
                    
                    if sm == 0 and sn == 0 and sp_ == 0:
                        st.error("两平面平行或重合，不能确定唯一的一条直线！")
                    else:
                        # 求直线上的一个点 (x0, y0, z0)
                        # 我们可以让某个非零方向分量对应的坐标为0，解其余两个
                        px0, py0, pz0 = sp.S(0), sp.S(0), sp.S(0)
                        if sm != 0:
                            # 设 z = 0 (实际上设什么都可以，这里用linsolve求特解更通用)
                            # 解方程组 A1*x + B1*y + C1*z + D1 = 0, A2*x + B2*y + C2*z + D2 = 0
                            pass
                        
                        # 更通用的方法：求系统 A*X = -D 的一个特解
                        # 这里为了符号精确，我们可以用 sp.solve
                        sol = sp.solve([pA1*x + pB1*y + pC1*z + pD1, pA2*x + pB2*y + pC2*z + pD2], (x, y, z), dict=True)
                        if sol:
                            # sol可能是通解，含有某个变量
                            # 我们只要代入那个变量=0即可得到一个特解
                            first_sol = sol[0]
                            # 找出特解
                            px0 = first_sol.get(x, x).subs({x:0, y:0, z:0})
                            py0 = first_sol.get(y, y).subs({x:0, y:0, z:0})
                            pz0 = first_sol.get(z, z).subs({x:0, y:0, z:0})
                            
                            st.write("方向向量 $\\vec{s} = \\vec{n_1} \\times \\vec{n_2}$:")
                            st.latex(rf"\vec{{s}} = ({sp.latex(sm)}, {sp.latex(sn)}, {sp.latex(sp_)})")
                            st.write("直线上一点 $M_0$:")
                            st.latex(rf"M_0({sp.latex(px0)}, {sp.latex(py0)}, {sp.latex(pz0)})")
                            
                            st.write("参数方程:")
                            st.latex(r"\begin{cases} x = " + sp.latex(px0 + sm*t) + r" \\ y = " + sp.latex(py0 + sn*t) + r" \\ z = " + sp.latex(pz0 + sp_*t) + r" \end{cases}")
                            
                            st.write("对称式方程:")
                            fracs = []
                            if sm != 0: fracs.append(rf"\frac{{x - ({sp.latex(px0)})}}{{{sp.latex(sm)}}}")
                            else: fracs.append(rf"x = {sp.latex(px0)}")
                            
                            if sn != 0: fracs.append(rf"\frac{{y - ({sp.latex(py0)})}}{{{sp.latex(sn)}}}")
                            else: fracs.append(rf"y = {sp.latex(py0)}")
                            
                            if sp_ != 0: fracs.append(rf"\frac{{z - ({sp.latex(pz0)})}}{{{sp.latex(sp_)}}}")
                            else: fracs.append(rf"z = {sp.latex(pz0)}")
                            
                            st.latex(" = ".join([f for f in fracs if "=" not in f]))
                            for f in fracs:
                                if "=" in f:
                                    st.latex(f)
                                    
                            # 3D visualization
                            t_vals = np.linspace(-10, 10, 100)
                            px0_f, py0_f, pz0_f = float(px0), float(py0), float(pz0)
                            sm_f, sn_f, sp_f = float(sm), float(sn), float(sp_)
                            
                            x_vals = px0_f + sm_f * t_vals
                            y_vals = py0_f + sn_f * t_vals
                            z_vals = pz0_f + sp_f * t_vals
                            
                            fig = go.Figure(data=[go.Scatter3d(x=x_vals, y=y_vals, z=z_vals, mode='lines', line=dict(color='blue', width=4), name='直线')])
                            fig.add_trace(go.Scatter3d(x=[px0_f], y=[py0_f], z=[pz0_f], mode='markers', marker=dict(size=5, color='red'), name='已知点 $M_0$'))
                            
                            # 也可以画出两个平面的一部分，不过为了清晰，这里主要画出直线
                            fig.update_layout(title='空间直线 (一般式)', width=700, height=500)
                            st.plotly_chart(fig)
                        else:
                            st.error("无法求出直线上的点，可能是方程无解。")
                except Exception as e:
                    st.error(f"错误: {e}")

    elif task == "三维空间中一点关于某个平面对称点":
        st.subheader("点关于平面对称")
        st.write("已知点 $P(x_0, y_0, z_0)$，平面 $Ax + By + Cz + D = 0$")
        col1, col2 = st.columns(2)
        with col1:
            x0 = st.text_input("x0", "1")
            live_render(x0, local_dict)
            live_render(x0, local_dict)
            y0 = st.text_input("y0", "2")
            live_render(y0, local_dict)
            live_render(y0, local_dict)
            z0 = st.text_input("z0", "3")
            live_render(z0, local_dict)
            live_render(z0, local_dict)
        with col2:
            A = st.text_input("A", "1")
            live_render(A, local_dict)
            live_render(A, local_dict)
            B = st.text_input("B", "1")
            live_render(B, local_dict)
            live_render(B, local_dict)
            C = st.text_input("C", "1")
            live_render(C, local_dict)
            live_render(C, local_dict)
            D = st.text_input("D", "-1")
            live_render(D, local_dict)
            live_render(D, local_dict)
            
        if st.button("计算对称点"):
            try:
                px0, py0, pz0 = parse_math(x0, local_dict), parse_math(y0, local_dict), parse_math(z0, local_dict)
                nA, nB, nC, nD = parse_math(A, local_dict), parse_math(B, local_dict), parse_math(C, local_dict), parse_math(D, local_dict)
                
                # 平面法向量 n = (A, B, C)
                # 过 P 点且垂直于平面的直线参数方程：x = x0 + At, y = y0 + Bt, z = z0 + Ct
                # 代入平面方程求交点 (投影点) Q
                t_val = sp.solve(nA*(px0 + nA*t) + nB*(py0 + nB*t) + nC*(pz0 + nC*t) + nD, t)[0]
                qx = px0 + nA*t_val
                qy = py0 + nB*t_val
                qz = pz0 + nC*t_val
                
                # 对称点 P'，满足 Q 是 PP' 的中点
                px_sym = 2*qx - px0
                py_sym = 2*qy - py0
                pz_sym = 2*qz - pz0
                
                st.write("投影点 (垂足):")
                st.latex(rf"Q\left({sp.latex(qx)}, {sp.latex(qy)}, {sp.latex(qz)}\right)")
                
                st.write("对称点:")
                st.latex(rf"P'\left({sp.latex(px_sym)}, {sp.latex(py_sym)}, {sp.latex(pz_sym)}\right)")
                
                # visualization
                st.write("3D 可视化:")
                if nC != 0:
                    z_expr = (-nA*x - nB*y - nD) / nC
                    z_func = sp.lambdify((x, y), z_expr, "numpy")
                    xv = np.linspace(float(qx)-5, float(qx)+5, 20)
                    yv = np.linspace(float(qy)-5, float(qy)+5, 20)
                    X, Y = np.meshgrid(xv, yv)
                    Z = z_func(X, Y)
                    
                    fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, opacity=0.5, name='平面')])
                    fig.add_trace(go.Scatter3d(x=[float(px0)], y=[float(py0)], z=[float(pz0)], mode='markers+text', marker=dict(size=5, color='red'), name='原点P', text=['P']))
                    fig.add_trace(go.Scatter3d(x=[float(px_sym)], y=[float(py_sym)], z=[float(pz_sym)], mode='markers+text', marker=dict(size=5, color='green'), name='对称点P\'', text=["P'"]))
                    fig.add_trace(go.Scatter3d(x=[float(qx)], y=[float(qy)], z=[float(qz)], mode='markers+text', marker=dict(size=4, color='blue'), name='垂足Q', text=['Q']))
                    fig.add_trace(go.Scatter3d(x=[float(px0), float(px_sym)], y=[float(py0), float(py_sym)], z=[float(pz0), float(pz_sym)], mode='lines', line=dict(color='yellow', width=2, dash='dash')))
                    fig.update_layout(width=700, height=500)
                    st.plotly_chart(fig)
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "空间直线被空间曲面所截弦长":
        st.subheader("直线被曲面所截弦长")
        st.write("直线方程：已知点和方向向量 $M_0(x_0,y_0,z_0), \\vec{s}=(m,n,p)$")
        col1, col2 = st.columns(2)
        with col1:
            x0 = st.text_input("x0", "0")
            live_render(x0, local_dict)
            live_render(x0, local_dict)
            y0 = st.text_input("y0", "0")
            live_render(y0, local_dict)
            live_render(y0, local_dict)
            z0 = st.text_input("z0", "0")
            live_render(z0, local_dict)
            live_render(z0, local_dict)
        with col2:
            m = st.text_input("m", "1")
            live_render(m, local_dict)
            live_render(m, local_dict)
            n = st.text_input("n", "1")
            live_render(n, local_dict)
            live_render(n, local_dict)
            p = st.text_input("p", "1")
            live_render(p, local_dict)
            live_render(p, local_dict)
            
        surf_str = st.text_input("曲面方程 F(x,y,z) = 0", r"x^2 + y^2 + z^2 - 3")
        live_render(surf_str, local_dict)
            
        live_render(surf_str, local_dict)
        
        if st.button("计算截弦长"):
            try:
                px0, py0, pz0 = parse_math(x0, local_dict), parse_math(y0, local_dict), parse_math(z0, local_dict)
                sm, sn, sp_ = parse_math(m, local_dict), parse_math(n, local_dict), parse_math(p, local_dict)
                F = parse_math(surf_str, local_dict)
                
                xt = px0 + sm*t
                yt = py0 + sn*t
                zt = pz0 + sp_*t
                
                eq_t = F.subs({x: xt, y: yt, z: zt})
                roots_t = sp.solve(eq_t, t)
                
                real_roots = [r for r in roots_t if r.is_real]
                
                if len(real_roots) < 2:
                    st.warning(f"直线与曲面交点少于2个（实数交点数: {len(real_roots)}），无法形成弦。")
                    for r in real_roots:
                        pt = (xt.subs(t, r), yt.subs(t, r), zt.subs(t, r))
                        st.write("交点:", pt)
                else:
                    st.write(f"找到 {len(real_roots)} 个实数交点:")
                    pts = []
                    for r in real_roots:
                        pt_x = xt.subs(t, r)
                        pt_y = yt.subs(t, r)
                        pt_z = zt.subs(t, r)
                        pts.append((pt_x, pt_y, pt_z))
                        st.latex(rf"\left({sp.latex(pt_x)}, {sp.latex(pt_y)}, {sp.latex(pt_z)}\right)")
                        
                    if len(real_roots) == 2:
                        dist = sp.sqrt((pts[0][0] - pts[1][0])**2 + (pts[0][1] - pts[1][1])**2 + (pts[0][2] - pts[1][2])**2)
                        st.write("弦长:")
                        st.latex(r"L = " + sp.latex(sp.simplify(dist)))
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "空间曲面在各个坐标平面上的投影方程":
        st.subheader("空间曲面的投影方程")
        st.write("已知曲面方程 $F(x,y,z) = 0$ 和 $G(x,y,z) = 0$ 确定的空间曲线（或曲面边界），求其在坐标平面上的投影柱面方程。")
        st.write("例如，求空间曲线在 xOy 平面上的投影，即消去 z。")
        F_str = st.text_input("方程 1: F(x,y,z) = 0", r"x^2 + y^2 + z^2 - 1")
        live_render(F_str, local_dict)
        live_render(F_str, local_dict)
        G_str = st.text_input("方程 2: G(x,y,z) = 0", r"x + y + z")
        live_render(G_str, local_dict)
        live_render(G_str, local_dict)
        
        if st.button("计算投影方程"):
            try:
                F = parse_math(F_str, local_dict)
                G = parse_math(G_str, local_dict)
                
                # 消去 z 得到 xOy 投影
                proj_xy = sp.resultant(F, G, z)
                st.write("在 xOy 平面上的投影方程 (消去 z):")
                if proj_xy == 0:
                    st.write("消元失败或恒为 0")
                else:
                    st.latex(sp.latex(sp.simplify(proj_xy)) + " = 0")
                
                # 消去 y 得到 xOz 投影
                proj_xz = sp.resultant(F, G, y)
                st.write("在 xOz 平面上的投影方程 (消去 y):")
                if proj_xz == 0:
                    st.write("消元失败或恒为 0")
                else:
                    st.latex(sp.latex(sp.simplify(proj_xz)) + " = 0")
                
                # 消去 x 得到 yOz 投影
                proj_yz = sp.resultant(F, G, x)
                st.write("在 yOz 平面上的投影方程 (消去 x):")
                if proj_yz == 0:
                    st.write("消元失败或恒为 0")
                else:
                    st.latex(sp.latex(sp.simplify(proj_yz)) + " = 0")
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "平面曲线围成区域面积":
        st.subheader("平面曲线围成区域面积")
        st.write("利用格林公式 $\\frac{1}{2}\\oint_L xdy - ydx$ 或普通定积分计算面积。")
        st.write("假设曲线由参数方程 $x=x(t), y=y(t)$ 给出，逆时针方向闭合。")
        xt = st.text_input("x(t)", r"a \cos(t)")
        live_render(xt, local_dict)
        live_render(xt, local_dict)
        yt = st.text_input("y(t)", r"b \sin(t)")
        live_render(yt, local_dict)
        live_render(yt, local_dict)
        t_lower = st.text_input("t 下限", "0")
        live_render(t_lower, local_dict)
        live_render(t_lower, local_dict)
        t_upper = st.text_input("t 上限", r"2\pi")
        live_render(t_upper, local_dict)
        live_render(t_upper, local_dict)
        
        if st.button("计算面积"):
            try:
                # Local symbols for custom constants if any
                a, b = sp.symbols('a b', positive=True)
                local_dict_curve = local_dict.copy()
                local_dict_curve.update({'a': a, 'b': b})
                
                xt_expr = parse_math(xt, local_dict_curve)
                yt_expr = parse_math(yt, local_dict_curve)
                ta = parse_math(t_lower, local_dict_curve)
                tb = parse_math(t_upper, local_dict_curve)
                
                dx = sp.diff(xt_expr, t)
                dy = sp.diff(yt_expr, t)
                
                integrand = (xt_expr * dy - yt_expr * dx) / 2
                area = sp.integrate(integrand, (t, ta, tb))
                if area.has(sp.Integral):
                    st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                
                st.latex(r"A = \frac{1}{2} \int_{" + sp.latex(ta) + "}^{" + sp.latex(tb) + r"} \left( x(t)y'(t) - y(t)x'(t) \right) dt")
                st.latex(r"A = " + sp.latex(sp.simplify(area)))
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "空间曲面自身面积":
        st.subheader("空间曲面面积")
        st.write("计算显式曲面 $z=z(x,y)$ 在区域 D 上的面积：$S = \\iint_D \\sqrt{1 + z_x^2 + z_y^2} dxdy$")
        zxy_str = st.text_input("曲面方程 z(x,y)", r"\sqrt{R^2 - x^2 - y^2}")
        live_render(zxy_str, local_dict)
        live_render(zxy_str, local_dict)
        st.write("积分区域 D:")
        col1, col2 = st.columns(2)
        with col1:
            x_lower = st.text_input("x 下限", r"-R")
            live_render(x_lower, local_dict)
            live_render(x_lower, local_dict)
            x_upper = st.text_input("x 上限", "R")
            live_render(x_upper, local_dict)
            live_render(x_upper, local_dict)
        with col2:
            y_lower = st.text_input("y 下限", r"-\sqrt{R^2 - x^2}")
            live_render(y_lower, local_dict)
            live_render(y_lower, local_dict)
            y_upper = st.text_input("y 上限", r"\sqrt{R^2 - x^2}")
            live_render(y_upper, local_dict)
            live_render(y_upper, local_dict)
            
        if st.button("计算曲面面积"):
            try:
                R = sp.symbols('R', positive=True)
                local_dict_surf = local_dict.copy()
                local_dict_surf.update({'R': R})
                
                zxy = parse_math(zxy_str, local_dict_surf)
                xa = parse_math(x_lower, local_dict_surf)
                xb = parse_math(x_upper, local_dict_surf)
                ya = parse_math(y_lower, local_dict_surf)
                yb = parse_math(y_upper, local_dict_surf)
                
                zx = sp.diff(zxy, x)
                zy = sp.diff(zxy, y)
                dS = sp.simplify(sp.sqrt(1 + zx**2 + zy**2))
                
                st.write("面积元 dS:")
                st.latex(r"dS = " + sp.latex(dS) + r" \,dxdy")
                
                area = sp.integrate(dS, (y, ya, yb), (x, xa, xb))
                if area.has(sp.Integral):
                    st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                st.latex(r"S = " + sp.latex(area))
            except Exception as e:
                st.error(f"错误: {e}\n提示: 某些复杂积分（如球面）在直角坐标系下符号积分非常慢或无法积出。建议在参数系下计算或仅作简单曲面的面积。")
