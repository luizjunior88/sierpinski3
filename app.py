import streamlit as st
import numpy as np
import plotly.graph_objects as go

# --- Configurações da Página ---
st.set_page_config(
    page_title="Triângulo de Sierpiński Interativo",
    layout="centered",
    initial_sidebar_state="auto"
)

# --- Título e Informações do Apresentador ---
st.title("O Triângulo de Sierpiński: Convergência e Construção Geométrica")
st.markdown(f"""
**Apresentador:** Luiz Júnior  
**Disciplina:** Aspetos Fundamentais no Ensino da Matemática
""")

# --- Descrição Matemática Rigorosa ---
st.header("Processo de Construção: Rigor Matemático e Convergência")

st.markdown("""
O Triângulo de Sierpiński ($\mathcal{S}$) é um dos fractais mais conhecidos, cuja construção pode ser definida de forma rigorosa através de um **Sistema de Funções Iteradas (SFI)** ou por um processo de remoção sucessiva.

### 1. Construção por Remoção (Método de Geração)

A construção do Triângulo de Sierpiński é um processo iterativo que define uma sequência de conjuntos fechados $T_0, T_1, T_2, \dots$, onde $T_{n+1} \subset T_n$. O fractal $\mathcal{S}$ é o limite desta sequência, o que demonstra a **convergência** do processo:
$$
\mathcal{S} = \bigcap_{n=0}^{\infty} T_n
$$

O processo iterativo segue os seguintes passos, conforme a imagem anexa:

*   **Passo 0 (Início):** Começa com um triângulo equilátero sólido ($T_0$).
*   **Passo 1 (Primeira iteração):** Divide-se o triângulo $T_0$ em quatro triângulos equiláteros menores, ligando os pontos médios de cada lado. Remove-se o triângulo central aberto. O conjunto resultante $T_1$ é a união dos três triângulos menores restantes nas "esquinas".
*   **Passo 2 (Segunda iteração):** Repete-se o processo para cada um dos três triângulos restantes em $T_1$. Divide-se cada um deles em quatro, e remove-se o triângulo central de cada um. O conjunto resultante é $T_2$.
*   **Iterações sucessivas:** Continua-se este processo infinitamente. Em cada passo, a área dos triângulos preenchidos diminui por um fator de $\frac{3}{4}$, e o número de buracos (triângulos removidos) aumenta exponencialmente.

### 2. Definição por Sistema de Funções Iteradas (SFI)

O Triângulo de Sierpiński é o único conjunto compacto não vazio $K \subset \mathbb{R}^2$ que é o atrator do SFI $\mathcal{F} = \{f_1, f_2, f_3\}$, onde $f_i$ são contrações de semelhança com razão $r = 1/2$.
$$
K = f_1(K) \cup f_2(K) \cup f_3(K)
$$

### 3. Dimensão Fractal

A **Dimensão de Hausdorff** do Triângulo de Sierpiński é dada por:
$$
D = \frac{\log(3)}{\log(2)} \approx 1.585
$$
Este valor, não inteiro, confirma sua natureza fractal.
""")

# --- Interface Interativa ---
st.header("Visualização Interativa da Construção")
st.sidebar.header("Controle de Iterações")

# Limite de iterações conforme solicitado (máximo 6)
max_iterations = 6
iterations = st.sidebar.slider(
    "Selecione o número de iterações (n):",
    min_value=0,
    max_value=max_iterations,
    value=4,
    step=1
)

# --- Lógica de Geração do Fractal (Método Geométrico Recursivo) ---

def get_midpoint(p1, p2):
    """Calcula o ponto médio entre dois pontos."""
    return (p1 + p2) / 2.0

def sierpinski_triangles(v1, v2, v3, depth):
    """
    Função recursiva que gera os vértices dos triângulos restantes na iteração 'depth'.
    Retorna uma lista de triângulos, onde cada triângulo é uma lista de 3 vértices.
    """
    if depth == 0:
        # Caso base: retorna o triângulo atual
        return [[v1, v2, v3]]
    
    # Pontos médios
    m1 = get_midpoint(v1, v2)
    m2 = get_midpoint(v2, v3)
    m3 = get_midpoint(v3, v1)
    
    # Chamadas recursivas para os 3 triângulos de "esquina"
    triangles = []
    triangles.extend(sierpinski_triangles(v1, m1, m3, depth - 1))
    triangles.extend(sierpinski_triangles(m1, v2, m2, depth - 1))
    triangles.extend(sierpinski_triangles(m3, m2, v3, depth - 1))
    
    return triangles

# --- Geração e Plotagem ---

# Vértices do triângulo inicial (para uma visualização padrão)
# Usamos um triângulo com base em y=0 e altura sqrt(3)/2
v_initial = np.array([
    [0.0, 0.0], 
    [1.0, 0.0], 
    [0.5, np.sqrt(3)/2]
])

# Gera a lista de todos os triângulos a serem desenhados
triangles_to_draw = sierpinski_triangles(v_initial[0], v_initial[1], v_initial[2], iterations)

# Prepara os dados para o Plotly
x_coords = []
y_coords = []
for triangle in triangles_to_draw:
    # Adiciona os 3 vértices do triângulo e o primeiro vértice novamente para fechar a forma
    x_coords.extend([triangle[0][0], triangle[1][0], triangle[2][0], triangle[0][0], None])
    y_coords.extend([triangle[0][1], triangle[1][1], triangle[2][1], triangle[0][1], None])

# Cria o gráfico Plotly
fig = go.Figure(data=[
    go.Scatter(
        x=x_coords, 
        y=y_coords, 
        mode='lines', 
        line=dict(color='purple', width=1.5),
        name=f'n={iterations} iterações'
    )
])

# Configurações do Plotly
fig.update_layout(
    title=f"Triângulo de Sierpiński (n={iterations}) - Construção Geométrica",
    xaxis=dict(visible=False, showgrid=False, zeroline=False),
    yaxis=dict(visible=False, showgrid=False, zeroline=False, scaleanchor="x", scaleratio=1),
    plot_bgcolor='white',
    height=600,
    margin=dict(l=20, r=20, t=50, b=20)
)

# Exibir o gráfico no Streamlit
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption(f"Visualização da construção geométrica após **n = {iterations}** iterações. O número de triângulos desenhados é $3^{{{iterations}}}$.")
