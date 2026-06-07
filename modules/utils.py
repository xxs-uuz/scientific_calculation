import streamlit as st
import sympy as sp
from sympy.parsing.latex import parse_latex

def parse_math(expr_str, custom_symbols=None):
    """
    Parse a LaTeX mathematical expression string.
    Replaces parsed symbols with custom_symbols if provided, ensuring properties like real=True are preserved.
    """
    if custom_symbols is None:
        custom_symbols = {}
        
    try:
        # Strictly use LaTeX parser
        expr = parse_latex(expr_str)
    except Exception as e:
        raise ValueError(f"无法解析 LaTeX 表达式: {expr_str}") from e

    # Substitute symbols for parse_latex result to ensure properties match custom_symbols
    subs_dict = {}
    for s in expr.free_symbols:
        if s.name in custom_symbols:
            subs_dict[s] = custom_symbols[s.name]
        else:
            subs_dict[s] = sp.Symbol(s.name, real=True)
            
    return expr.subs(subs_dict)

def live_render(expr_str, local_dict=None):
    """
    Helper function to provide live LaTeX rendering of an input string in Streamlit.
    """
    if not expr_str or not expr_str.strip():
        return None
        
    # Directly render the raw string using Streamlit's native KaTeX support
    # This provides a much smoother, native LaTeX rendering experience
    st.latex(expr_str)
    
    # Try to parse it for downstream usage, but if it fails (e.g. while typing),
    # we just return None. The visual rendering is already done above.
    try:
        expr = parse_math(expr_str, local_dict)
        return expr
    except Exception:
        st.caption("表达式解析中 (可能未输入完成)...")
        return None
