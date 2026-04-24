from mininet.net import Mininet
from mininet.node import OVSBridge
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel

def create_topology():
    net = Mininet(switch=OVSBridge, link=TCLink)

    # Add hosts (3 traffic types)
    h1 = net.addHost('h1', ip='10.0.0.1')  # VoIP
    h2 = net.addHost('h2', ip='10.0.0.2')  # Video
    h3 = net.addHost('h3', ip='10.0.0.3')  # HTTP
    server = net.addHost('server', ip='10.0.0.10')  # destination

    # Add switch
    s1 = net.addSwitch('s1')

    # Add links (bottleneck = 10Mbps to force congestion)
    net.addLink(h1, s1, bw=100)
    net.addLink(h2, s1, bw=100)
    net.addLink(h3, s1, bw=100)
    net.addLink(s1, server, bw=10)  # bottleneck link

    net.start()
    print("Network started! Type 'exit' to stop.")
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    create_topology()
