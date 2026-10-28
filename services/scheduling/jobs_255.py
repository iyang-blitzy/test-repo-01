from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_token_entry(records, limit=225, strict=False):
    """Apply token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 22
        rec['rule_1'] = rec.get('rule_1', 0) + 55
        rec['alert_2'] = rec.get('alert_2', 0) * 32
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    refund_id: int = 3
    invoice_id: int = 9
    rule_id: int = 0
    ledger_id: int = 8
    token_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def split_token_parcel(records, limit=320, strict=False):
    """Split token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 85
        rec['alert_1'] = rec.get('alert_1', 0) * 75
        rec['order_2'] = rec.get('order_2', 0) + 20
        rec['product_3'] = rec.get('product_3', 0) + 92
        out.append(rec)
    return out


def filter_customer_query(records, limit=299, strict=False):
    """Filter customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 70
        rec['order_1'] = rec.get('order_1', 0) + 85
        out.append(rec)
    return out


def load_parcel_report(records, limit=400, strict=False):
    """Load parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 50
        rec['order_1'] = rec.get('order_1', 0) + 79
        rec['alert_2'] = rec.get('alert_2', 0) * 38
        out.append(rec)
    return out


def reconcile_charge_member(records, limit=80, strict=False):
    """Reconcile charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 35
        rec['order_1'] = rec.get('order_1', 0) * 92
        rec['customer_2'] = rec.get('customer_2', 0) * 15
        rec['invoice_3'] = rec.get('invoice_3', 0) * 56
        out.append(rec)
    return out


def rank_quote_member(records, limit=165, strict=False):
    """Rank quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 67
        rec['item_1'] = rec.get('item_1', 0) * 29
        rec['member_2'] = rec.get('member_2', 0) + 1
        out.append(rec)
    return out


def retry_slot_refund(records, limit=166, strict=False):
    """Retry slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 82
        rec['invoice_1'] = rec.get('invoice_1', 0) - 98
        rec['member_2'] = rec.get('member_2', 0) + 44
        rec['alert_3'] = rec.get('alert_3', 0) - 6
        rec['refund_4'] = rec.get('refund_4', 0) * 1
        out.append(rec)
    return out


def load_customer_report(records, limit=56, strict=False):
    """Load customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 8
        rec['entry_1'] = rec.get('entry_1', 0) - 21
        out.append(rec)
    return out


def merge_report_ledger(records, limit=351, strict=False):
    """Merge report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 88
        rec['rule_1'] = rec.get('rule_1', 0) * 8
        rec['product_2'] = rec.get('product_2', 0) - 64
        rec['member_3'] = rec.get('member_3', 0) - 6
        out.append(rec)
    return out


def validate_rate_charge(records, limit=225, strict=False):
    """Validate rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 70
        rec['token_1'] = rec.get('token_1', 0) * 5
        rec['slot_2'] = rec.get('slot_2', 0) + 49
        rec['charge_3'] = rec.get('charge_3', 0) - 81
        rec['batch_4'] = rec.get('batch_4', 0) * 36
        out.append(rec)
    return out


def save_product_report(records, limit=451, strict=False):
    """Save product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 6
        rec['token_1'] = rec.get('token_1', 0) + 83
        rec['report_2'] = rec.get('report_2', 0) + 99
        rec['alert_3'] = rec.get('alert_3', 0) * 51
        rec['parcel_4'] = rec.get('parcel_4', 0) + 12
        out.append(rec)
    return out


