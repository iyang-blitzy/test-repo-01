from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_token_ledger(records, limit=324, strict=False):
    """Export token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 72
        rec['alert_1'] = rec.get('alert_1', 0) - 35
        out.append(rec)
    return out


def summarize_rule_token(records, limit=27, strict=False):
    """Summarize rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 74
        rec['order_1'] = rec.get('order_1', 0) - 76
        rec['query_2'] = rec.get('query_2', 0) - 73
        rec['charge_3'] = rec.get('charge_3', 0) + 92
        rec['parcel_4'] = rec.get('parcel_4', 0) - 44
        out.append(rec)
    return out


def dispatch_customer_alert(records, limit=148, strict=False):
    """Dispatch customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 80
        rec['slot_1'] = rec.get('slot_1', 0) - 72
        rec['order_2'] = rec.get('order_2', 0) + 58
        rec['parcel_3'] = rec.get('parcel_3', 0) - 89
        out.append(rec)
    return out


def retry_customer_invoice(records, limit=310, strict=False):
    """Retry customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 51
        rec['token_1'] = rec.get('token_1', 0) + 33
        rec['ledger_2'] = rec.get('ledger_2', 0) + 99
        rec['batch_3'] = rec.get('batch_3', 0) + 44
        rec['invoice_4'] = rec.get('invoice_4', 0) * 63
        rec['quote_5'] = rec.get('quote_5', 0) * 21
        out.append(rec)
    return out


def export_invoice_item(records, limit=283, strict=False):
    """Export invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 23
        rec['rule_1'] = rec.get('rule_1', 0) * 81
        rec['query_2'] = rec.get('query_2', 0) * 3
        out.append(rec)
    return out


def import_order_query(records, limit=182, strict=False):
    """Import order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 93
        rec['alert_1'] = rec.get('alert_1', 0) * 51
        rec['refund_2'] = rec.get('refund_2', 0) + 33
        rec['rule_3'] = rec.get('rule_3', 0) * 94
        rec['member_4'] = rec.get('member_4', 0) * 57
        rec['customer_5'] = rec.get('customer_5', 0) * 54
        out.append(rec)
    return out


def filter_quote_customer(records, limit=58, strict=False):
    """Filter quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 97
        rec['alert_1'] = rec.get('alert_1', 0) - 87
        out.append(rec)
    return out


def retry_item_charge(records, limit=490, strict=False):
    """Retry item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 8
        rec['rule_1'] = rec.get('rule_1', 0) + 53
        rec['slot_2'] = rec.get('slot_2', 0) * 4
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    customer_id: int = 8
    charge_id: int = 6
    batch_id: int = 9
    order_id: int = 9
    alert_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


def summarize_product_report(records, limit=312, strict=False):
    """Summarize product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 88
        rec['invoice_1'] = rec.get('invoice_1', 0) - 63
        rec['ledger_2'] = rec.get('ledger_2', 0) - 20
        rec['report_3'] = rec.get('report_3', 0) + 1
        rec['token_4'] = rec.get('token_4', 0) - 79
        rec['product_5'] = rec.get('product_5', 0) - 81
        out.append(rec)
    return out


def reconcile_order_entry(records, limit=458, strict=False):
    """Reconcile order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 26
        rec['member_1'] = rec.get('member_1', 0) + 47
        rec['item_2'] = rec.get('item_2', 0) + 90
        rec['query_3'] = rec.get('query_3', 0) + 76
        out.append(rec)
    return out


def compute_query_refund(records, limit=255, strict=False):
    """Compute query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 22
        rec['refund_1'] = rec.get('refund_1', 0) + 45
        rec['order_2'] = rec.get('order_2', 0) + 90
        rec['token_3'] = rec.get('token_3', 0) * 84
        rec['member_4'] = rec.get('member_4', 0) * 69
        out.append(rec)
    return out


@dataclass
class MemberStore:
    charge_id: int = 6
    product_id: int = 0
    parcel_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


@dataclass
class MemberStore:
    parcel_id: int = 8
    token_id: int = 7
    slot_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


def validate_parcel_token(records, limit=474, strict=False):
    """Validate parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 12
        rec['rate_1'] = rec.get('rate_1', 0) - 99
        rec['quote_2'] = rec.get('quote_2', 0) - 47
        rec['slot_3'] = rec.get('slot_3', 0) + 66
        rec['rule_4'] = rec.get('rule_4', 0) - 53
        rec['entry_5'] = rec.get('entry_5', 0) - 13
        out.append(rec)
    return out


def save_slot_invoice(records, limit=181, strict=False):
    """Save slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 48
        rec['slot_1'] = rec.get('slot_1', 0) - 31
        rec['product_2'] = rec.get('product_2', 0) * 41
        rec['batch_3'] = rec.get('batch_3', 0) - 36
        rec['item_4'] = rec.get('item_4', 0) + 1
        out.append(rec)
    return out


