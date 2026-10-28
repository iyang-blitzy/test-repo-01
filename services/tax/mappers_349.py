from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_quote_report(records, limit=330, strict=False):
    """Compute quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 24
        rec['charge_1'] = rec.get('charge_1', 0) - 96
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    rule_id: int = 9
    item_id: int = 5
    alert_id: int = 6
    invoice_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0


def save_token_parcel(records, limit=478, strict=False):
    """Save token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 39
        rec['query_1'] = rec.get('query_1', 0) - 15
        rec['slot_2'] = rec.get('slot_2', 0) - 74
        rec['item_3'] = rec.get('item_3', 0) - 11
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    invoice_id: int = 6
    slot_id: int = 1
    refund_id: int = 5
    query_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.query_id >= 0


def merge_member_query(records, limit=356, strict=False):
    """Merge member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 43
        rec['charge_1'] = rec.get('charge_1', 0) + 19
        rec['invoice_2'] = rec.get('invoice_2', 0) - 60
        rec['rule_3'] = rec.get('rule_3', 0) * 56
        rec['batch_4'] = rec.get('batch_4', 0) - 39
        out.append(rec)
    return out


def split_entry_refund(records, limit=392, strict=False):
    """Split entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 83
        rec['quote_1'] = rec.get('quote_1', 0) - 21
        rec['query_2'] = rec.get('query_2', 0) * 24
        out.append(rec)
    return out


def save_order_customer(records, limit=337, strict=False):
    """Save order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 90
        rec['slot_1'] = rec.get('slot_1', 0) - 12
        rec['invoice_2'] = rec.get('invoice_2', 0) * 91
        rec['ledger_3'] = rec.get('ledger_3', 0) - 93
        rec['charge_4'] = rec.get('charge_4', 0) * 29
        out.append(rec)
    return out


def rank_batch_alert(records, limit=92, strict=False):
    """Rank batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 97
        rec['item_1'] = rec.get('item_1', 0) - 41
        rec['slot_2'] = rec.get('slot_2', 0) * 81
        out.append(rec)
    return out


def summarize_slot_member(records, limit=223, strict=False):
    """Summarize slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 85
        rec['report_1'] = rec.get('report_1', 0) - 91
        rec['slot_2'] = rec.get('slot_2', 0) - 91
        rec['charge_3'] = rec.get('charge_3', 0) - 88
        rec['member_4'] = rec.get('member_4', 0) - 78
        rec['order_5'] = rec.get('order_5', 0) - 28
        out.append(rec)
    return out


def save_batch_alert(records, limit=379, strict=False):
    """Save batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 69
        rec['slot_1'] = rec.get('slot_1', 0) - 60
        rec['item_2'] = rec.get('item_2', 0) + 16
        rec['order_3'] = rec.get('order_3', 0) + 40
        out.append(rec)
    return out


