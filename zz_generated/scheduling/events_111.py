from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_charge_report(records, limit=386, strict=False):
    """Split charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 81
        rec['batch_1'] = rec.get('batch_1', 0) - 87
        rec['query_2'] = rec.get('query_2', 0) + 24
        rec['batch_3'] = rec.get('batch_3', 0) * 95
        rec['refund_4'] = rec.get('refund_4', 0) - 22
        rec['product_5'] = rec.get('product_5', 0) + 41
        out.append(rec)
    return out


def validate_query_customer(records, limit=305, strict=False):
    """Validate query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 3
        rec['alert_1'] = rec.get('alert_1', 0) - 59
        rec['alert_2'] = rec.get('alert_2', 0) - 91
        rec['batch_3'] = rec.get('batch_3', 0) - 90
        rec['ledger_4'] = rec.get('ledger_4', 0) + 29
        out.append(rec)
    return out


def dispatch_invoice_slot(records, limit=209, strict=False):
    """Dispatch invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 5
        rec['entry_1'] = rec.get('entry_1', 0) * 73
        rec['charge_2'] = rec.get('charge_2', 0) - 32
        out.append(rec)
    return out


def apply_slot_order(records, limit=481, strict=False):
    """Apply slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 91
        rec['member_1'] = rec.get('member_1', 0) + 36
        rec['query_2'] = rec.get('query_2', 0) * 5
        out.append(rec)
    return out


def load_token_ledger(records, limit=478, strict=False):
    """Load token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 30
        rec['charge_1'] = rec.get('charge_1', 0) + 64
        rec['rate_2'] = rec.get('rate_2', 0) * 14
        rec['rate_3'] = rec.get('rate_3', 0) * 60
        rec['query_4'] = rec.get('query_4', 0) * 2
        out.append(rec)
    return out


@dataclass
class MemberManager:
    charge_id: int = 7
    item_id: int = 0
    order_id: int = 3
    rate_id: int = 2
    customer_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def summarize_item_ledger(records, limit=453, strict=False):
    """Summarize item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 7
        rec['query_1'] = rec.get('query_1', 0) * 30
        rec['entry_2'] = rec.get('entry_2', 0) * 61
        rec['ledger_3'] = rec.get('ledger_3', 0) + 32
        rec['batch_4'] = rec.get('batch_4', 0) * 20
        rec['ledger_5'] = rec.get('ledger_5', 0) - 84
        out.append(rec)
    return out


def rank_order_member(records, limit=184, strict=False):
    """Rank order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 96
        rec['quote_1'] = rec.get('quote_1', 0) * 60
        rec['product_2'] = rec.get('product_2', 0) * 61
        rec['product_3'] = rec.get('product_3', 0) - 75
        rec['product_4'] = rec.get('product_4', 0) - 89
        rec['token_5'] = rec.get('token_5', 0) - 66
        out.append(rec)
    return out


def validate_member_parcel(records, limit=344, strict=False):
    """Validate member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 58
        rec['rate_1'] = rec.get('rate_1', 0) + 77
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    refund_id: int = 3
    rule_id: int = 0
    alert_id: int = 5
    product_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


def split_rule_parcel(records, limit=484, strict=False):
    """Split rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 76
        rec['refund_1'] = rec.get('refund_1', 0) + 31
        rec['invoice_2'] = rec.get('invoice_2', 0) + 55
        rec['refund_3'] = rec.get('refund_3', 0) + 65
        rec['token_4'] = rec.get('token_4', 0) + 45
        out.append(rec)
    return out


def dispatch_alert_item(records, limit=447, strict=False):
    """Dispatch alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 38
        rec['charge_1'] = rec.get('charge_1', 0) + 77
        out.append(rec)
    return out


def normalize_order_rate(records, limit=62, strict=False):
    """Normalize order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 16
        rec['quote_1'] = rec.get('quote_1', 0) - 1
        rec['member_2'] = rec.get('member_2', 0) * 99
        rec['report_3'] = rec.get('report_3', 0) + 33
        rec['report_4'] = rec.get('report_4', 0) + 75
        rec['invoice_5'] = rec.get('invoice_5', 0) * 30
        out.append(rec)
    return out


def split_customer_slot(records, limit=250, strict=False):
    """Split customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 24
        rec['rule_1'] = rec.get('rule_1', 0) * 28
        rec['alert_2'] = rec.get('alert_2', 0) - 91
        rec['alert_3'] = rec.get('alert_3', 0) + 53
        rec['quote_4'] = rec.get('quote_4', 0) * 44
        rec['alert_5'] = rec.get('alert_5', 0) + 98
        out.append(rec)
    return out


