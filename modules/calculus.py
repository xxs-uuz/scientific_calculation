from modules.utils import parse_math, live_render
import streamlit as st
import sympy as sp
import plotly.graph_objects as go
import numpy as np

def render_page():
    st.title("微积分与矢量分析")
    
    # Define common variables
    x, y, z, t, u, v = sp.symbols('x y z t u v', real=True)
    local_dict = {'x': x, 'y': y, 'z': z, 't': t, 'u': u, 'v': v}
    
    task = st.selectbox("选择计算任务", [
        "多元函数求导 (偏导数/全微分)",
        "二元函数极大值/极小值",
        "二元函数条件极值 (拉格朗日乘数法)",
        "不定积分与定积分",
        "多重积分 (二重/三重积分)",
        "曲线积分",
        "曲面积分",
        "梯度、散度、旋度",
        "格林公式/高斯公式计算与验证"
    ])

    if task == "多元函数求导 (偏导数/全微分)":
        st.subheader("多元函数求导")
        expr_str = st.text_input("输入多元函数 f(x,y,z) (如 x**2*y + sin(z))", "x**2 * y + sp.sin(z)")
        live_render(expr_str, local_dict)
        if st.button("计算"):
            try:
                f = parse_math(expr_str, local_dict)
                st.latex(r"f(x, y, z) = " + sp.latex(f))
                df_dx = sp.diff(f, x)
                df_dy = sp.diff(f, y)
                df_dz = sp.diff(f, z)
                st.write("偏导数:")
                st.latex(r"\frac{\partial f}{\partial x} = " + sp.latex(df_dx))
                st.latex(r"\frac{\partial f}{\partial y} = " + sp.latex(df_dy))
                st.latex(r"\frac{\partial f}{\partial z} = " + sp.latex(df_dz))
                st.write("全微分:")
                st.latex(r"df = \left(" + sp.latex(df_dx) + r"\right)dx + \left(" + sp.latex(df_dy) + r"\right)dy + \left(" + sp.latex(df_dz) + r"\right)dz")
            except Exception as e:
                st.error(f"解析错误: {e}")

    elif task == "二元函数极大值/极小值":
        st.subheader("二元函数极值计算")
        expr_str = st.text_input("输入二元函数 f(x,y) (如 x**3 + y**3 - 3*x*y)", "x**3 + y**3 - 3*x*y")
        live_render(expr_str, local_dict)
        if st.button("计算极值"):
            try:
                f = parse_math(expr_str, local_dict)
                st.latex(r"f(x, y) = " + sp.latex(f))
                
                fx = sp.diff(f, x)
                fy = sp.diff(f, y)
                fxx = sp.diff(fx, x)
                fyy = sp.diff(fy, y)
                fxy = sp.diff(fx, y)
                
                st.write("一阶偏导数:")
                st.latex(r"f_x = " + sp.latex(fx) + r",\quad f_y = " + sp.latex(fy))
                
                # 求解驻点
                critical_points = sp.solve([fx, fy], (x, y), dict=True)
                if not critical_points:
                    st.write("无驻点")
                else:
                    for pt in critical_points:
                        if x in pt and y in pt:
                            x0, y0 = pt[x], pt[y]
                            # Only consider real points
                            if x0.is_real and y0.is_real:
                                A = fxx.subs({x: x0, y: y0})
                                B = fxy.subs({x: x0, y: y0})
                                C = fyy.subs({x: x0, y: y0})
                                Delta = A*C - B**2
                                
                                val = f.subs({x: x0, y: y0})
                                st.write(f"驻点: ({sp.latex(x0)}, {sp.latex(y0)})")
                                st.latex(r"\Delta = AC - B^2 = " + sp.latex(Delta) + r",\quad A = " + sp.latex(A))
                                if Delta > 0:
                                    if A > 0:
                                        st.success(f"取得极小值: {sp.latex(val)}")
                                    elif A < 0:
                                        st.success(f"取得极大值: {sp.latex(val)}")
                                elif Delta < 0:
                                    st.warning(f"不是极值点 (鞍点)，函数值: {sp.latex(val)}")
                                else:
                                    st.info(f"无法用二阶充分条件判断，函数值: {sp.latex(val)}")
                
                # 尝试绘制 3D 图像
                st.write("3D 可视化:")
                # Convert sympy to numpy for plotting
                f_np = sp.lambdify((x, y), f, "numpy")
                x_vals = np.linspace(-5, 5, 50)
                y_vals = np.linspace(-5, 5, 50)
                X, Y = np.meshgrid(x_vals, y_vals)
                Z = f_np(X, Y)
                
                fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y)])
                fig.update_layout(title='二元函数图像', autosize=False, width=700, height=500)
                st.plotly_chart(fig)
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "二元函数条件极值 (拉格朗日乘数法)":
        st.subheader("二元函数条件极值")
        f_str = st.text_input("目标函数 f(x,y)", "x*y")
        live_render(f_str, local_dict)
        g_str = st.text_input("约束条件 g(x,y) = 0", "x**2 + y**2 - 1")
        live_render(g_str, local_dict)
        if st.button("计算条件极值"):
            try:
                f = parse_math(f_str, local_dict)
                g = parse_math(g_str, local_dict)
                lam = sp.symbols('lambda', real=True)
                L = f + lam * g
                
                st.latex(r"L(x, y, \lambda) = " + sp.latex(L))
                Lx = sp.diff(L, x)
                Ly = sp.diff(L, y)
                Llam = sp.diff(L, lam)
                
                sols = sp.solve([Lx, Ly, Llam], (x, y, lam), dict=True)
                for sol in sols:
                    if x in sol and y in sol:
                        x0, y0 = sol[x], sol[y]
                        if x0.is_real and y0.is_real:
                            val = f.subs({x: x0, y: y0})
                            st.write(f"在点 ({sp.latex(x0)}, {sp.latex(y0)}) 取得极值: ")
                            st.latex(r"f = " + sp.latex(val))
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "不定积分与定积分":
        st.subheader("积分计算")
        expr_str = st.text_input("被积函数 f(x)", "sin(x)*exp(x)")
        live_render(expr_str, local_dict)
        integral_type = st.radio("类型", ["不定积分", "定积分"])
        if integral_type == "定积分":
            col1, col2 = st.columns(2)
            with col1:
                lower = st.text_input("下限", "0")
                live_render(lower, local_dict)
            with col2:
                upper = st.text_input("上限", "pi")
                live_render(upper, local_dict)
        
        if st.button("计算积分"):
            try:
                f = parse_math(expr_str, local_dict)
                if integral_type == "不定积分":
                    res = sp.integrate(f, x)
                    if res.has(sp.Integral):
                        st.warning('该积分无法用初等函数或常见特殊函数的有限组合表示（无闭式解）。')
                        st.latex(r"\int " + sp.latex(f) + r" \,dx = " + sp.latex(res))
                    else:
                        st.latex(r"\int " + sp.latex(f) + r" \,dx = " + sp.latex(res) + r" + C")
                else:
                    a = parse_math(lower, local_dict)
                    b = parse_math(upper, local_dict)
                    res = sp.integrate(f, (x, a, b))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\int_{" + sp.latex(a) + r"}^{" + sp.latex(b) + r"} " + sp.latex(f) + r" \,dx = " + sp.latex(res))
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "多重积分 (二重/三重积分)":
        st.subheader("多重积分")
        integral_type = st.radio("积分类型", ["二重积分", "三重积分"])
        if integral_type == "二重积分":
            f_str = st.text_input("被积函数 f(x,y)", "x**2 + y**2")
            live_render(f_str, local_dict)
            col1, col2 = st.columns(2)
            with col1:
                x_lower = st.text_input("x 下限", "0")
                live_render(x_lower, local_dict)
                x_upper = st.text_input("x 上限", "1")
                live_render(x_upper, local_dict)
            with col2:
                y_lower = st.text_input("y 下限 (可包含 x)", "0")
                live_render(y_lower, local_dict)
                y_upper = st.text_input("y 上限 (可包含 x)", "1-x")
                live_render(y_upper, local_dict)
                
            if st.button("计算二重积分"):
                try:
                    f = parse_math(f_str, local_dict)
                    x_a = parse_math(x_lower, local_dict)
                    x_b = parse_math(x_upper, local_dict)
                    y_a = parse_math(y_lower, local_dict)
                    y_b = parse_math(y_upper, local_dict)
                    
                    res = sp.integrate(f, (y, y_a, y_b), (x, x_a, x_b))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\iint_D " + sp.latex(f) + r" \,dxdy = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")
        else:
            f_str = st.text_input("被积函数 f(x,y,z)", "x*y*z")
            live_render(f_str, local_dict)
            st.write("积分限 (从内到外: z, y, x)")
            col1, col2 = st.columns(2)
            with col1:
                z_lower = st.text_input("z 下限", "0")
                live_render(z_lower, local_dict)
                y_lower = st.text_input("y 下限", "0")
                live_render(y_lower, local_dict)
                x_lower = st.text_input("x 下限", "0")
                live_render(x_lower, local_dict)
            with col2:
                z_upper = st.text_input("z 上限 (可含 x,y)", "1-x-y")
                live_render(z_upper, local_dict)
                y_upper = st.text_input("y 上限 (可含 x)", "1-x")
                live_render(y_upper, local_dict)
                x_upper = st.text_input("x 上限", "1")
                live_render(x_upper, local_dict)
                
            if st.button("计算三重积分"):
                try:
                    f = parse_math(f_str, local_dict)
                    z_a, z_b = parse_math(z_lower, local_dict), parse_math(z_upper, local_dict)
                    y_a, y_b = parse_math(y_lower, local_dict), parse_math(y_upper, local_dict)
                    x_a, x_b = parse_math(x_lower, local_dict), parse_math(x_upper, local_dict)
                    
                    res = sp.integrate(f, (z, z_a, z_b), (y, y_a, y_b), (x, x_a, x_b))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\iiint_\Omega " + sp.latex(f) + r" \,dxdydz = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")

    elif task == "曲线积分":
        st.subheader("曲线积分")
        type_line = st.radio("类型", ["第一类曲线积分 (对弧长)", "第二类曲线积分 (对坐标)"])
        
        st.write("曲线参数方程: x=x(t), y=y(t), z=z(t) (如果是平面曲线，z设为0)")
        xt = st.text_input("x(t)", "cos(t)")
        live_render(xt, local_dict)
        yt = st.text_input("y(t)", "sin(t)")
        live_render(yt, local_dict)
        zt = st.text_input("z(t)", "0")
        live_render(zt, local_dict)
        t_lower = st.text_input("t 下限", "0")
        live_render(t_lower, local_dict)
        t_upper = st.text_input("t 上限", "2*pi")
        live_render(t_upper, local_dict)
        
        if type_line == "第一类曲线积分 (对弧长)":
            f_str = st.text_input("被积函数 f(x,y,z)", "x**2 + y**2")
            live_render(f_str, local_dict)
            if st.button("计算第一类曲线积分"):
                try:
                    f = parse_math(f_str, local_dict)
                    xt_expr = parse_math(xt, local_dict)
                    yt_expr = parse_math(yt, local_dict)
                    zt_expr = parse_math(zt, local_dict)
                    ta, tb = parse_math(t_lower, local_dict), parse_math(t_upper, local_dict)
                    
                    dxdt = sp.diff(xt_expr, t)
                    dydt = sp.diff(yt_expr, t)
                    dzdt = sp.diff(zt_expr, t)
                    ds = sp.sqrt(dxdt**2 + dydt**2 + dzdt**2)
                    
                    integrand = f.subs({x: xt_expr, y: yt_expr, z: zt_expr}) * ds
                    res = sp.integrate(integrand, (t, ta, tb))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\int_L " + sp.latex(f) + r" \,ds = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")
                    
        elif type_line == "第二类曲线积分 (对坐标)":
            st.write("向量场 F = (P, Q, R)")
            P_str = st.text_input("P(x,y,z)", "-y")
            live_render(P_str, local_dict)
            Q_str = st.text_input("Q(x,y,z)", "x")
            live_render(Q_str, local_dict)
            R_str = st.text_input("R(x,y,z)", "0")
            live_render(R_str, local_dict)
            if st.button("计算第二类曲线积分"):
                try:
                    P, Q, R = parse_math(P_str, local_dict), parse_math(Q_str, local_dict), parse_math(R_str, local_dict)
                    xt_expr, yt_expr, zt_expr = parse_math(xt, local_dict), parse_math(yt, local_dict), parse_math(zt, local_dict)
                    ta, tb = parse_math(t_lower, local_dict), parse_math(t_upper, local_dict)
                    
                    dxdt = sp.diff(xt_expr, t)
                    dydt = sp.diff(yt_expr, t)
                    dzdt = sp.diff(zt_expr, t)
                    
                    integrand = (P.subs({x: xt_expr, y: yt_expr, z: zt_expr}) * dxdt +
                                 Q.subs({x: xt_expr, y: yt_expr, z: zt_expr}) * dydt +
                                 R.subs({x: xt_expr, y: yt_expr, z: zt_expr}) * dzdt)
                    res = sp.integrate(integrand, (t, ta, tb))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\int_L P\,dx + Q\,dy + R\,dz = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")

    elif task == "曲面积分":
        st.subheader("曲面积分")
        st.write("暂时支持以 z=z(x,y) 形式给出的曲面。投影区域在 x-y 平面")
        type_surf = st.radio("类型", ["第一类曲面积分 (对面积)", "第二类曲面积分 (对坐标)"])
        zxy_str = st.text_input("曲面方程 z(x,y)", "sqrt(1 - x**2 - y**2)")
        live_render(zxy_str, local_dict)
        x_lower = st.text_input("x 下限", "-1")
        live_render(x_lower, local_dict)
        x_upper = st.text_input("x 上限", "1")
        live_render(x_upper, local_dict)
        y_lower = st.text_input("y 下限", "-sqrt(1-x**2)")
        live_render(y_lower, local_dict)
        y_upper = st.text_input("y 上限", "sqrt(1-x**2)")
        live_render(y_upper, local_dict)
        
        if type_surf == "第一类曲面积分 (对面积)":
            f_str = st.text_input("被积函数 f(x,y,z)", "z")
            live_render(f_str, local_dict)
            if st.button("计算第一类曲面积分"):
                try:
                    zxy = parse_math(zxy_str, local_dict)
                    f = parse_math(f_str, local_dict)
                    xa, xb = parse_math(x_lower, local_dict), parse_math(x_upper, local_dict)
                    ya, yb = parse_math(y_lower, local_dict), parse_math(y_upper, local_dict)
                    
                    dzdx = sp.diff(zxy, x)
                    dzdy = sp.diff(zxy, y)
                    dS = sp.sqrt(1 + dzdx**2 + dzdy**2)
                    
                    integrand = f.subs({z: zxy}) * dS
                    res = sp.integrate(integrand, (y, ya, yb), (x, xa, xb))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\iint_\Sigma " + sp.latex(f) + r" \,dS = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")
        else:
            st.write("向量场 F = (P, Q, R)，默认取上侧 (法向量指向 z 正半轴)")
            P_str = st.text_input("P(x,y,z)", "0")
            live_render(P_str, local_dict)
            Q_str = st.text_input("Q(x,y,z)", "0")
            live_render(Q_str, local_dict)
            R_str = st.text_input("R(x,y,z)", "z")
            live_render(R_str, local_dict)
            if st.button("计算第二类曲面积分"):
                try:
                    zxy = parse_math(zxy_str, local_dict)
                    P, Q, R = parse_math(P_str, local_dict), parse_math(Q_str, local_dict), parse_math(R_str, local_dict)
                    xa, xb = parse_math(x_lower, local_dict), parse_math(x_upper, local_dict)
                    ya, yb = parse_math(y_lower, local_dict), parse_math(y_upper, local_dict)
                    
                    dzdx = sp.diff(zxy, x)
                    dzdy = sp.diff(zxy, y)
                    
                    integrand = -P.subs({z: zxy})*dzdx - Q.subs({z: zxy})*dzdy + R.subs({z: zxy})
                    res = sp.integrate(integrand, (y, ya, yb), (x, xa, xb))
                    if res.has(sp.Integral):
                        st.warning('该积分在当前坐标系下难以求出初等解析解 (或计算耗时过长)，以下为化简后的积分式：')
                    st.latex(r"\iint_\Sigma P\,dydz + Q\,dzdx + R\,dxdy = " + sp.latex(res))
                except Exception as e:
                    st.error(f"错误: {e}")

    elif task == "梯度、散度、旋度":
        st.subheader("梯度、散度、旋度计算")
        scalar_str = st.text_input("标量场 u(x,y,z) [用于计算梯度]", "x**2 * y * z")
        live_render(scalar_str, local_dict)
        vec_P = st.text_input("向量场 P(x,y,z)", "x*y")
        live_render(vec_P, local_dict)
        vec_Q = st.text_input("向量场 Q(x,y,z)", "y*z")
        live_render(vec_Q, local_dict)
        vec_R = st.text_input("向量场 R(x,y,z)", "z*x")
        live_render(vec_R, local_dict)
        
        if st.button("计算场论微分"):
            try:
                u = parse_math(scalar_str, local_dict)
                P, Q, R = parse_math(vec_P, local_dict), parse_math(vec_Q, local_dict), parse_math(vec_R, local_dict)
                
                grad_u = [sp.diff(u, x), sp.diff(u, y), sp.diff(u, z)]
                div_F = sp.diff(P, x) + sp.diff(Q, y) + sp.diff(R, z)
                curl_F = [sp.diff(R, y) - sp.diff(Q, z),
                          sp.diff(P, z) - sp.diff(R, x),
                          sp.diff(Q, x) - sp.diff(P, y)]
                
                st.write("梯度 (Gradient):")
                st.latex(r"\nabla u = \left(" + sp.latex(grad_u[0]) + ", " + sp.latex(grad_u[1]) + ", " + sp.latex(grad_u[2]) + r"\right)")
                
                st.write("散度 (Divergence):")
                st.latex(r"\nabla \cdot \vec{F} = " + sp.latex(div_F))
                
                st.write("旋度 (Curl):")
                st.latex(r"\nabla \times \vec{F} = \left(" + sp.latex(curl_F[0]) + ", " + sp.latex(curl_F[1]) + ", " + sp.latex(curl_F[2]) + r"\right)")
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "格林公式/高斯公式计算与验证":
        st.subheader("格林公式 / 高斯公式")
        formula = st.radio("选择公式", ["格林公式", "高斯公式"])
        if formula == "格林公式":
            st.write("将线积分化为二重积分: $\\oint_L Pdx + Qdy = \\iint_D (\\frac{\\partial Q}{\\partial x} - \\frac{\\partial P}{\\partial y}) dxdy$")
            P_str = st.text_input("P(x,y)", "-y")
            live_render(P_str, local_dict)
            Q_str = st.text_input("Q(x,y)", "x")
            live_render(Q_str, local_dict)
            if st.button("计算被积函数转换"):
                try:
                    P = parse_math(P_str, local_dict)
                    Q = parse_math(Q_str, local_dict)
                    dQdx = sp.diff(Q, x)
                    dPdy = sp.diff(P, y)
                    integrand = sp.simplify(dQdx - dPdy)
                    st.latex(r"\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = " + sp.latex(integrand))
                except Exception as e:
                    st.error(f"错误: {e}")
        else:
            st.write("将面积分化为三重积分: $\\oiint_S Pdydz + Qdzdx + Rdxdy = \\iiint_V (\\frac{\\partial P}{\\partial x} + \\frac{\\partial Q}{\\partial y} + \\frac{\\partial R}{\\partial z}) dV$")
            P_str = st.text_input("P(x,y,z)", "x**3")
            live_render(P_str, local_dict)
            Q_str = st.text_input("Q(x,y,z)", "y**3")
            live_render(Q_str, local_dict)
            R_str = st.text_input("R(x,y,z)", "z**3")
            live_render(R_str, local_dict)
            if st.button("计算被积函数转换"):
                try:
                    P, Q, R = parse_math(P_str, local_dict), parse_math(Q_str, local_dict), parse_math(R_str, local_dict)
                    div_F = sp.simplify(sp.diff(P, x) + sp.diff(Q, y) + sp.diff(R, z))
                    st.latex(r"\nabla \cdot \vec{F} = " + sp.latex(div_F))
                except Exception as e:
                    st.error(f"错误: {e}")

