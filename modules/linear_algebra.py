import streamlit as st
import sympy as sp
import numpy as np
import plotly.graph_objects as go
from modules.utils import parse_math, live_render

def parse_matrix(mat_str, local_dict=None):
    rows = mat_str.strip().split('\n')
    mat = []
    for row in rows:
        if not row.strip(): continue
        elements = row.split(',')
        mat.append([parse_math(e.strip(), local_dict) for e in elements])
    return sp.Matrix(mat)

def render_page():
    st.title("线性代数与矩阵分析")
    
    # Common variables
    x, y, z, t = sp.symbols('x y z t', real=True)
    local_dict = {'x': x, 'y': y, 'z': z, 't': t}
    
    task = st.selectbox("选择计算任务", [
        "向量基本运算 (模长/点乘/叉乘/夹角)",
        "矩阵基本运算 (加减乘/转置/行列式/逆/秩)",
        "矩阵特征值与特征向量",
        "线性方程组求解 (Ax = b)"
    ])
    
    if task == "向量基本运算 (模长/点乘/叉乘/夹角)":
        st.subheader("向量基本运算")
        st.write("请输入向量，元素用英文逗号分隔，如: `1, 2, 3` 或 `x, y, z`")
        
        v1_str = st.text_input("向量 a", "1, 2, 3")
        v2_str = st.text_input("向量 b", "4, 5, 6")
        
        if st.button("计算向量"):
            try:
                v1_list = [parse_math(e.strip(), local_dict) for e in v1_str.split(',')]
                v2_list = [parse_math(e.strip(), local_dict) for e in v2_str.split(',')]
                
                v1 = sp.Matrix(v1_list)
                v2 = sp.Matrix(v2_list)
                
                st.write("向量 $\\vec{a}$ 和 $\\vec{b}$:")
                st.latex(r"\vec{a} = " + sp.latex(v1.T) + r"^T, \quad \vec{b} = " + sp.latex(v2.T) + r"^T")
                
                if len(v1) == len(v2):
                    # Dot product
                    dot_prod = v1.dot(v2)
                    st.write("点乘 (内积):")
                    st.latex(r"\vec{a} \cdot \vec{b} = " + sp.latex(sp.simplify(dot_prod)))
                    
                    # Norms
                    norm_v1 = v1.norm()
                    norm_v2 = v2.norm()
                    st.write("模长 (范数):")
                    st.latex(r"|\vec{a}| = " + sp.latex(sp.simplify(norm_v1)) + r", \quad |\vec{b}| = " + sp.latex(sp.simplify(norm_v2)))
                    
                    # Angle
                    if norm_v1 != 0 and norm_v2 != 0:
                        cos_theta = dot_prod / (norm_v1 * norm_v2)
                        theta = sp.acos(cos_theta)
                        st.write("夹角:")
                        st.latex(r"\theta = \arccos\left(" + sp.latex(sp.simplify(cos_theta)) + r"\right) = " + sp.latex(sp.simplify(theta)))
                    
                    # Cross product (only for 3D)
                    if len(v1) == 3:
                        cross_prod = v1.cross(v2)
                        st.write("叉乘 (外积):")
                        st.latex(r"\vec{a} \times \vec{b} = " + sp.latex(sp.simplify(cross_prod).T) + r"^T")
                        
                        # 3D Visualization
                        if len(v1.free_symbols) == 0 and len(v2.free_symbols) == 0:
                            st.write("3D 向量可视化:")
                            v1_np = np.array(v1).astype(float).flatten()
                            v2_np = np.array(v2).astype(float).flatten()
                            cross_np = np.array(cross_prod).astype(float).flatten()
                            
                            fig = go.Figure()
                            # Vector a
                            fig.add_trace(go.Scatter3d(x=[0, v1_np[0]], y=[0, v1_np[1]], z=[0, v1_np[2]], mode='lines+markers+text', name='向量 a', text=['', 'a'], line=dict(color='blue', width=6)))
                            # Vector b
                            fig.add_trace(go.Scatter3d(x=[0, v2_np[0]], y=[0, v2_np[1]], z=[0, v2_np[2]], mode='lines+markers+text', name='向量 b', text=['', 'b'], line=dict(color='green', width=6)))
                            # Cross product
                            fig.add_trace(go.Scatter3d(x=[0, cross_np[0]], y=[0, cross_np[1]], z=[0, cross_np[2]], mode='lines+markers+text', name='a x b', text=['', 'a×b'], line=dict(color='red', width=6)))
                            
                            fig.update_layout(title="向量叉乘可视化", width=700, height=500)
                            st.plotly_chart(fig)
                else:
                    st.error("向量维度不一致，无法计算。")
            except Exception as e:
                st.error(f"解析错误: {e}")

    elif task == "矩阵基本运算 (加减乘/转置/行列式/逆/秩)":
        st.subheader("矩阵基本运算")
        st.write("请输入矩阵，行之间用回车换行，元素之间用英文逗号分隔。")
        
        col1, col2 = st.columns(2)
        with col1:
            mat_A_str = st.text_area("矩阵 A", "1, 2\n3, 4")
        with col2:
            mat_B_str = st.text_area("矩阵 B", "5, 6\n7, 8")
            
        op = st.radio("选择运算", ["A + B", "A - B", "A * B", "A 的转置 (A^T)", "A 的行列式 (|A|)", "A 的逆矩阵 (A^-1)", "A 的秩 (rank(A))"])
        
        if st.button("计算"):
            try:
                A = parse_matrix(mat_A_str, local_dict)
                st.latex(r"A = " + sp.latex(A))
                
                if op in ["A + B", "A - B", "A * B"]:
                    B = parse_matrix(mat_B_str, local_dict)
                    st.latex(r"B = " + sp.latex(B))
                    
                    if op == "A + B":
                        st.latex(r"A + B = " + sp.latex(sp.simplify(A + B)))
                    elif op == "A - B":
                        st.latex(r"A - B = " + sp.latex(sp.simplify(A - B)))
                    elif op == "A * B":
                        st.latex(r"A \times B = " + sp.latex(sp.simplify(A * B)))
                        
                elif op == "A 的转置 (A^T)":
                    st.latex(r"A^T = " + sp.latex(A.T))
                elif op == "A 的行列式 (|A|)":
                    if A.shape[0] != A.shape[1]:
                        st.error("行列式只能用于方阵！")
                    else:
                        st.latex(r"|A| = " + sp.latex(sp.simplify(A.det())))
                elif op == "A 的逆矩阵 (A^-1)":
                    if A.shape[0] != A.shape[1]:
                        st.error("只有方阵可能有逆矩阵！")
                    else:
                        det_A = sp.simplify(A.det())
                        if det_A == 0:
                            st.warning("矩阵的行列式为 0，该矩阵不可逆。")
                        else:
                            st.latex(r"A^{-1} = " + sp.latex(sp.simplify(A.inv())))
                elif op == "A 的秩 (rank(A))":
                    st.latex(r"\text{rank}(A) = " + sp.latex(A.rank()))
            except Exception as e:
                st.error(f"解析或计算错误: {e}")

    elif task == "矩阵特征值与特征向量":
        st.subheader("矩阵特征值与特征向量")
        st.write("请输入一个方阵，行之间用回车换行，元素之间用英文逗号分隔。")
        
        mat_A_str = st.text_area("矩阵 A", "4, -2\n1,  1")
        if st.button("计算特征值与特征向量"):
            try:
                A = parse_matrix(mat_A_str, local_dict)
                st.latex(r"A = " + sp.latex(A))
                
                if A.shape[0] != A.shape[1]:
                    st.error("特征值只能用于方阵！")
                else:
                    eigenvals = A.eigenvals()
                    st.write("**特征值 (Eigenvalues):**")
                    for val, mult in eigenvals.items():
                        st.latex(r"\lambda = " + sp.latex(val) + rf"\quad (\text{{代数重数: }} {mult})")
                    
                    eigenvects = A.eigenvects()
                    st.write("**特征向量 (Eigenvectors):**")
                    for val, mult, vects in eigenvects:
                        st.latex(r"\text{对于 } \lambda = " + sp.latex(val) + ":")
                        for v in vects:
                            st.latex(sp.latex(v))
                            
                    # 2D / 3D Visualization of transformation if matrix is numeric 2x2 or 3x3
                    if len(A.free_symbols) == 0 and A.shape[0] in [2, 3]:
                        st.write("**矩阵线性变换可视化 (标准基向量):**")
                        A_np = np.array(A).astype(float)
                        
                        if A.shape[0] == 3:
                            # 3D
                            fig = go.Figure()
                            bases = [np.array([1,0,0]), np.array([0,1,0]), np.array([0,0,1])]
                            colors = ['red', 'green', 'blue']
                            names = ['i', 'j', 'k']
                            
                            for i in range(3):
                                # Original
                                fig.add_trace(go.Scatter3d(x=[0, bases[i][0]], y=[0, bases[i][1]], z=[0, bases[i][2]], mode='lines+text', line=dict(color=colors[i], dash='dash', width=3), text=['', names[i]], name=f'原基向量 {names[i]}'))
                                # Transformed
                                t_v = A_np @ bases[i]
                                fig.add_trace(go.Scatter3d(x=[0, t_v[0]], y=[0, t_v[1]], z=[0, t_v[2]], mode='lines+text+markers', line=dict(color=colors[i], width=6), text=['', f"A{names[i]}"], name=f'变换后 A{names[i]}'))
                            
                            fig.update_layout(title="3D 线性变换", width=700, height=500)
                            st.plotly_chart(fig)
                        elif A.shape[0] == 2:
                            # 2D (visualize using 3D plot with z=0 for consistency)
                            fig = go.Figure()
                            bases = [np.array([1,0]), np.array([0,1])]
                            colors = ['red', 'green']
                            names = ['i', 'j']
                            
                            for i in range(2):
                                # Original
                                fig.add_trace(go.Scatter3d(x=[0, bases[i][0]], y=[0, bases[i][1]], z=[0, 0], mode='lines+text', line=dict(color=colors[i], dash='dash', width=3), text=['', names[i]], name=f'原基向量 {names[i]}'))
                                # Transformed
                                t_v = A_np @ bases[i]
                                fig.add_trace(go.Scatter3d(x=[0, t_v[0]], y=[0, t_v[1]], z=[0, 0], mode='lines+text+markers', line=dict(color=colors[i], width=6), text=['', f"A{names[i]}"], name=f'变换后 A{names[i]}'))
                            
                            fig.update_layout(title="2D 线性变换", width=700, height=500)
                            st.plotly_chart(fig)
            except Exception as e:
                st.error(f"错误: {e}")

    elif task == "线性方程组求解 (Ax = b)":
        st.subheader("线性方程组求解")
        st.write("求解 $Ax = b$")
        
        col1, col2 = st.columns(2)
        with col1:
            mat_A_str = st.text_area("系数矩阵 A", "1, 2, 3\n4, 5, 6\n7, 8, 10")
        with col2:
            vec_b_str = st.text_area("常数向量 b", "1\n2\n3")
            
        if st.button("求解"):
            try:
                A = parse_matrix(mat_A_str, local_dict)
                b = parse_matrix(vec_b_str, local_dict)
                
                st.latex(r"A = " + sp.latex(A) + r", \quad b = " + sp.latex(b))
                
                if A.shape[0] != b.shape[0]:
                    st.error("A 的行数必须等于 b 的行数（方程个数）！")
                else:
                    # solve via linsolve
                    system = A, b
                    solution = sp.linsolve(system)
                    
                    if not solution:
                        st.warning("该方程组无解。")
                    else:
                        st.write("方程组的解为:")
                        # Solution is a finite set of tuples
                        for sol in solution:
                            st.latex(r"x = " + sp.latex(sp.Matrix(sol)))
            except Exception as e:
                st.error(f"错误: {e}")
