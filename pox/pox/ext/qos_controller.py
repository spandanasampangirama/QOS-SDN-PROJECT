from pox.core import core
from pox.lib.util import dpidToStr
import pox.openflow.libopenflow_01 as of
from pox.lib.packet.ethernet import ethernet
from pox.lib.packet.ipv4 import ipv4
from pox.lib.packet.udp import udp
from pox.lib.packet.tcp import tcp

log = core.getLogger()

# Priority levels for each traffic type
PRIORITY_VOIP  = 100   # UDP port 5004 - highest
PRIORITY_VIDEO = 80    # TCP port 8080
PRIORITY_HTTP  = 50    # TCP port 80
PRIORITY_FTP   = 10    # TCP port 21 - lowest

class QoSController(object):

    def __init__(self, connection):
        self.connection = connection
        # Listen for packet_in events from this switch
        connection.addListeners(self)
        log.info("QoS Controller connected to switch: %s" % dpidToStr(connection.dpid))
        # Install QoS flow rules immediately on connection
        self.install_qos_rules()

    def install_qos_rules(self):
        """Install priority flow rules on the switch."""
        log.info("Installing QoS flow rules...")

        # Rule 1: VoIP traffic (UDP port 5004) - HIGHEST priority
        msg = of.ofp_flow_mod()
        msg.priority = PRIORITY_VOIP
        msg.match.dl_type = 0x0800       # IPv4
        msg.match.nw_proto = 17          # UDP
        msg.match.tp_dst = 5004          # VoIP port
        msg.actions.append(of.ofp_action_output(port=of.OFPP_NORMAL))
        self.connection.send(msg)
        log.info("Rule installed: VoIP (UDP/5004) priority=%d" % PRIORITY_VOIP)

        # Rule 2: Video streaming (TCP port 8080)
        msg = of.ofp_flow_mod()
        msg.priority = PRIORITY_VIDEO
        msg.match.dl_type = 0x0800
        msg.match.nw_proto = 6           # TCP
        msg.match.tp_dst = 8080
        msg.actions.append(of.ofp_action_output(port=of.OFPP_NORMAL))
        self.connection.send(msg)
        log.info("Rule installed: Video (TCP/8080) priority=%d" % PRIORITY_VIDEO)

        # Rule 3: HTTP web traffic (TCP port 80)
        msg = of.ofp_flow_mod()
        msg.priority = PRIORITY_HTTP
        msg.match.dl_type = 0x0800
        msg.match.nw_proto = 6
        msg.match.tp_dst = 80
        msg.actions.append(of.ofp_action_output(port=of.OFPP_NORMAL))
        self.connection.send(msg)
        log.info("Rule installed: HTTP (TCP/80) priority=%d" % PRIORITY_HTTP)

        # Rule 4: FTP background traffic (TCP port 21) - LOWEST priority
        msg = of.ofp_flow_mod()
        msg.priority = PRIORITY_FTP
        msg.match.dl_type = 0x0800
        msg.match.nw_proto = 6
        msg.match.tp_dst = 21
        msg.actions.append(of.ofp_action_output(port=of.OFPP_NORMAL))
        self.connection.send(msg)
        log.info("Rule installed: FTP (TCP/21) priority=%d" % PRIORITY_FTP)

        log.info("All 4 QoS rules installed successfully!")

    def _handle_PacketIn(self, event):
        """
        packet_in is triggered when a packet arrives at the switch
        and no existing flow rule matches it.
        We log it and let normal forwarding handle it.
        """
        packet = event.parsed
        log.info("packet_in from switch %s — src=%s dst=%s" % (
            dpidToStr(event.dpid),
            str(packet.src),
            str(packet.dst)
        ))

def launch():
    """Called by POX to start this component."""
    def start_switch(event):
        log.info("Switch connected: %s" % dpidToStr(event.dpid))
        QoSController(event.connection)
    core.openflow.addListenerByName("ConnectionUp", start_switch)
    log.info("QoS Priority Controller launched!")
