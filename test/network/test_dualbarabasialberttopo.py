from qns.network.topology.dualbarabasialberttopo import DualBarabasiAlbertTopology


def test_dual_barabasi_albert_topo():
    nodes_number = 10
    edges_num1 = 1
    edges_num2 = 2
    ts = []
    for i in range(10):
        tn = DualBarabasiAlbertTopology(nodes_number=nodes_number,
                                        edges_num1=edges_num1,
                                        edges_num2=edges_num2,
                                        prob=0.5)
        nl, ll = tn.build()
        assert (len(nl) == nodes_number)
        assert (len(set(nl)) == nodes_number)
        ts.append((nl, ll))


def test_dual_barabasi_albert_minimal_topo():
    # Regression test: edges_num1 == edges_num2 == 1 used to raise
    # NameError (undefined `n2`) in the node_num == 1 boundary branch.
    tn = DualBarabasiAlbertTopology(nodes_number=2,
                                    edges_num1=1,
                                    edges_num2=1,
                                    prob=0.5)
    nl, ll = tn.build()
    assert (len(nl) == 2)
    assert (len(set(nl)) == 2)
    assert (len(ll) == 1)
    for node in nl:
        assert (len(node.qchannels) == 1)


def test_dual_barabasi_albert_channel_names():
    # Regression test: channels attached to new nodes used to reuse the
    # stale `l{n1}-{n2}` name from the initial-clique loop, and the
    # boundary branch appended nl[0] instead of the new node.
    nodes_number = 5
    tn = DualBarabasiAlbertTopology(nodes_number=nodes_number,
                                    edges_num1=1,
                                    edges_num2=2,
                                    prob=0.5)
    nl, ll = tn.build()
    assert (len(nl) == nodes_number)
    assert (len(set(nl)) == nodes_number)
    # every channel name must be unique
    assert (len(set(qc.name for qc in ll)) == len(ll))
    # every channel name must reflect the two nodes it connects
    for node in nl:
        for qc in node.qchannels:
            assert (node.name in qc.name)
