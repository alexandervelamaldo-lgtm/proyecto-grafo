// Representación gráfica del mapa
const nodes = new vis.DataSet([
  { id: 1, label: "Santa Cruz" },
  { id: 2, label: "Montero" },
  { id: 3, label: "Cotoca" },
  { id: 4, label: "Warnes" },
  { id: 5, label: "Buena Vista" },
  { id: 6, label: "San José" },
]);

const edges = new vis.DataSet([
  { from: 1, to: 2, label: "50 km" },
  { from: 1, to: 3, label: "25 km" },
  { from: 2, to: 4, label: "20 km" },
  { from: 4, to: 3, label: "40 km" },
  { from: 2, to: 5, label: "35 km" },
  { from: 3, to: 6, label: "80 km" },
]);

const container = document.getElementById("mynetwork");
const data = { nodes: nodes, edges: edges };
const options = {
  nodes: {
    color: { background: "#3498db", border: "#1f618d" },
    font: { color: "white" },
  },
  edges: { arrows: "to", color: "#7f8c8d" },
  physics: false,
};
new vis.Network(container, data, options);
