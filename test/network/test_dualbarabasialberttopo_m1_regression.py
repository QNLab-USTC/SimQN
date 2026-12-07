from qns.network.network import QuantumNetwork
from qns.network.topology.dualbarabasialberttopo import DualBarabasiAlbertTopology


def test_dual_barabasi_albert_topo_m1_regression():
    """
    Regression test: edges_num1 == edges_num2 == 1 is explicitly allowed by the
    constructor's validation, but previously crashed with NameError inside the
    `node_num == 1 and i == 1` boundary branch of creat_topo() (undefined `n2`),
    and the boundary branch appended the already-present first node instead of
    the newly created node.
    """
    topo = DualBarabasiAlbertTopology(nodes_number=5, edges_num1=1, edges_num2=1, prob=0.5)
    net = QuantumNetwork(topo)

    # all nodes_number nodes are present, with unique names
    assert len(net.nodes) == 5
    node_names = [n.name for n in net.nodes]
    assert len(set(node_names)) == 5
    assert set(node_names) == {f"n{i}" for i in range(1, 6)}

    # every channel is named after its actual endpoints,
    # following the same convention as BarabasiAlbertTopology
    for qc in net.qchannels:
        endpoints = {str(node) for node in qc.node_list}
        assert set(qc.name[1:].split("-")) == endpoints


def test_dual_barabasi_albert_topo_growth_channel_names():
    """
    Growth-phase channels must be named after their real endpoints
    (f"l{n_i}-{n}") instead of repeating the stale initial-clique name.
    """
    topo = DualBarabasiAlbertTopology(nodes_number=6, edges_num1=1, edges_num2=2, prob=0.5)
    net = QuantumNetwork(topo)

    assert len(net.nodes) == 6
    for qc in net.qchannels:
        endpoints = {str(node) for node in qc.node_list}
        assert set(qc.name[1:].split("-")) == endpoints
