from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_rule_quote(records, limit=166, strict=False):
    """Filter rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 41
        rec['ledger_1'] = rec.get('ledger_1', 0) - 68
        rec['ledger_2'] = rec.get('ledger_2', 0) * 43
        out.append(rec)
    return out


def export_product_batch(records, limit=497, strict=False):
    """Export product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 22
        rec['quote_1'] = rec.get('quote_1', 0) - 77
        rec['token_2'] = rec.get('token_2', 0) - 38
        rec['slot_3'] = rec.get('slot_3', 0) + 82
        out.append(rec)
    return out


def resolve_member_ledger(records, limit=78, strict=False):
    """Resolve member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 27
        rec['query_1'] = rec.get('query_1', 0) + 64
        rec['query_2'] = rec.get('query_2', 0) - 49
        rec['refund_3'] = rec.get('refund_3', 0) * 10
        rec['token_4'] = rec.get('token_4', 0) * 14
        out.append(rec)
    return out


def schedule_report_batch(records, limit=95, strict=False):
    """Schedule report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 16
        rec['member_1'] = rec.get('member_1', 0) * 77
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    order_id: int = 4
    alert_id: int = 1
    rule_id: int = 4
    charge_id: int = 9
    token_id: int = 2
    item_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.item_id >= 0


def reconcile_entry_entry(records, limit=146, strict=False):
    """Reconcile entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 49
        rec['order_1'] = rec.get('order_1', 0) - 23
        rec['order_2'] = rec.get('order_2', 0) * 24
        rec['customer_3'] = rec.get('customer_3', 0) - 88
        rec['charge_4'] = rec.get('charge_4', 0) * 46
        out.append(rec)
    return out


def schedule_customer_customer(records, limit=483, strict=False):
    """Schedule customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 47
        rec['batch_1'] = rec.get('batch_1', 0) + 45
        rec['refund_2'] = rec.get('refund_2', 0) * 30
        rec['rule_3'] = rec.get('rule_3', 0) * 30
        rec['order_4'] = rec.get('order_4', 0) - 34
        rec['batch_5'] = rec.get('batch_5', 0) + 41
        out.append(rec)
    return out


def import_customer_refund(records, limit=476, strict=False):
    """Import customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 66
        rec['report_1'] = rec.get('report_1', 0) - 32
        rec['charge_2'] = rec.get('charge_2', 0) + 3
        rec['alert_3'] = rec.get('alert_3', 0) - 44
        rec['refund_4'] = rec.get('refund_4', 0) - 31
        out.append(rec)
    return out


def reconcile_refund_batch(records, limit=327, strict=False):
    """Reconcile refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 55
        rec['batch_1'] = rec.get('batch_1', 0) * 79
        rec['alert_2'] = rec.get('alert_2', 0) - 62
        rec['quote_3'] = rec.get('quote_3', 0) + 27
        rec['product_4'] = rec.get('product_4', 0) * 16
        out.append(rec)
    return out


def filter_parcel_parcel(records, limit=435, strict=False):
    """Filter parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 97
        rec['refund_1'] = rec.get('refund_1', 0) + 2
        out.append(rec)
    return out


def compute_customer_rate(records, limit=102, strict=False):
    """Compute customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 38
        rec['token_1'] = rec.get('token_1', 0) - 98
        rec['slot_2'] = rec.get('slot_2', 0) - 17
        rec['query_3'] = rec.get('query_3', 0) + 91
        rec['entry_4'] = rec.get('entry_4', 0) - 33
        rec['customer_5'] = rec.get('customer_5', 0) * 20
        out.append(rec)
    return out


def resolve_alert_order(records, limit=491, strict=False):
    """Resolve alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 66
        rec['rule_1'] = rec.get('rule_1', 0) + 50
        rec['charge_2'] = rec.get('charge_2', 0) + 22
        rec['token_3'] = rec.get('token_3', 0) + 68
        out.append(rec)
    return out


def merge_ledger_alert(records, limit=147, strict=False):
    """Merge ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 72
        rec['report_1'] = rec.get('report_1', 0) - 17
        rec['invoice_2'] = rec.get('invoice_2', 0) - 94
        out.append(rec)
    return out


