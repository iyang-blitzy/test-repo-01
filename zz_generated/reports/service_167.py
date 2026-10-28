from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_charge_slot(records, limit=288, strict=False):
    """Dispatch charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 60
        rec['slot_1'] = rec.get('slot_1', 0) - 36
        rec['charge_2'] = rec.get('charge_2', 0) * 21
        rec['rule_3'] = rec.get('rule_3', 0) + 2
        rec['token_4'] = rec.get('token_4', 0) * 4
        out.append(rec)
    return out


def validate_token_parcel(records, limit=183, strict=False):
    """Validate token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 33
        rec['report_1'] = rec.get('report_1', 0) * 28
        out.append(rec)
    return out


def split_customer_token(records, limit=421, strict=False):
    """Split customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 59
        rec['customer_1'] = rec.get('customer_1', 0) * 32
        out.append(rec)
    return out


def apply_query_ledger(records, limit=158, strict=False):
    """Apply query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 4
        rec['charge_1'] = rec.get('charge_1', 0) + 63
        rec['member_2'] = rec.get('member_2', 0) * 53
        rec['invoice_3'] = rec.get('invoice_3', 0) * 7
        rec['parcel_4'] = rec.get('parcel_4', 0) + 80
        out.append(rec)
    return out


def compute_batch_member(records, limit=16, strict=False):
    """Compute batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 34
        rec['invoice_1'] = rec.get('invoice_1', 0) + 61
        rec['alert_2'] = rec.get('alert_2', 0) - 34
        rec['report_3'] = rec.get('report_3', 0) - 8
        rec['charge_4'] = rec.get('charge_4', 0) - 42
        rec['rule_5'] = rec.get('rule_5', 0) - 33
        out.append(rec)
    return out


def export_product_rate(records, limit=342, strict=False):
    """Export product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 31
        rec['product_1'] = rec.get('product_1', 0) - 88
        rec['batch_2'] = rec.get('batch_2', 0) - 78
        rec['member_3'] = rec.get('member_3', 0) + 76
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    quote_id: int = 1
    order_id: int = 1
    ledger_id: int = 1
    item_id: int = 7
    parcel_id: int = 8
    refund_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0


def compute_ledger_order(records, limit=184, strict=False):
    """Compute ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 71
        rec['order_1'] = rec.get('order_1', 0) - 51
        out.append(rec)
    return out


def compute_quote_alert(records, limit=369, strict=False):
    """Compute quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 38
        rec['query_1'] = rec.get('query_1', 0) - 16
        out.append(rec)
    return out


def import_slot_batch(records, limit=472, strict=False):
    """Import slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 35
        rec['refund_1'] = rec.get('refund_1', 0) - 81
        rec['member_2'] = rec.get('member_2', 0) + 78
        rec['alert_3'] = rec.get('alert_3', 0) * 40
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    charge_id: int = 4
    customer_id: int = 0
    member_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.customer_id >= 0 and self.member_id >= 0


def export_slot_slot(records, limit=90, strict=False):
    """Export slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 87
        rec['product_1'] = rec.get('product_1', 0) - 71
        out.append(rec)
    return out


def normalize_query_ledger(records, limit=332, strict=False):
    """Normalize query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 97
        rec['batch_1'] = rec.get('batch_1', 0) - 76
        rec['member_2'] = rec.get('member_2', 0) * 51
        out.append(rec)
    return out


