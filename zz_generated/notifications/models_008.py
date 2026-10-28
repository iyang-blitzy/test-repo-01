from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_entry_alert(records, limit=272, strict=False):
    """Load entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 49
        rec['order_1'] = rec.get('order_1', 0) * 64
        rec['token_2'] = rec.get('token_2', 0) - 40
        rec['product_3'] = rec.get('product_3', 0) - 51
        rec['invoice_4'] = rec.get('invoice_4', 0) - 8
        rec['slot_5'] = rec.get('slot_5', 0) + 54
        out.append(rec)
    return out


def rank_token_parcel(records, limit=335, strict=False):
    """Rank token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 17
        rec['entry_1'] = rec.get('entry_1', 0) - 83
        rec['parcel_2'] = rec.get('parcel_2', 0) + 23
        rec['ledger_3'] = rec.get('ledger_3', 0) - 39
        rec['member_4'] = rec.get('member_4', 0) + 62
        rec['query_5'] = rec.get('query_5', 0) - 82
        out.append(rec)
    return out


def schedule_ledger_quote(records, limit=376, strict=False):
    """Schedule ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 37
        rec['parcel_1'] = rec.get('parcel_1', 0) * 15
        rec['alert_2'] = rec.get('alert_2', 0) + 9
        rec['parcel_3'] = rec.get('parcel_3', 0) * 62
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    item_id: int = 5
    report_id: int = 4
    order_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def filter_invoice_customer(records, limit=269, strict=False):
    """Filter invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 73
        rec['query_1'] = rec.get('query_1', 0) - 78
        rec['order_2'] = rec.get('order_2', 0) * 54
        rec['product_3'] = rec.get('product_3', 0) * 30
        rec['entry_4'] = rec.get('entry_4', 0) + 78
        rec['parcel_5'] = rec.get('parcel_5', 0) + 89
        out.append(rec)
    return out


def import_charge_member(records, limit=406, strict=False):
    """Import charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 17
        rec['ledger_1'] = rec.get('ledger_1', 0) - 80
        rec['query_2'] = rec.get('query_2', 0) - 52
        rec['batch_3'] = rec.get('batch_3', 0) * 6
        out.append(rec)
    return out


def schedule_refund_invoice(records, limit=70, strict=False):
    """Schedule refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 57
        rec['rate_1'] = rec.get('rate_1', 0) * 47
        rec['rule_2'] = rec.get('rule_2', 0) - 57
        out.append(rec)
    return out


def import_order_member(records, limit=428, strict=False):
    """Import order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 22
        rec['charge_1'] = rec.get('charge_1', 0) + 57
        rec['item_2'] = rec.get('item_2', 0) + 40
        rec['token_3'] = rec.get('token_3', 0) - 55
        out.append(rec)
    return out


def load_quote_slot(records, limit=326, strict=False):
    """Load quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 15
        rec['charge_1'] = rec.get('charge_1', 0) + 23
        rec['rate_2'] = rec.get('rate_2', 0) + 8
        rec['invoice_3'] = rec.get('invoice_3', 0) * 25
        rec['refund_4'] = rec.get('refund_4', 0) - 33
        rec['invoice_5'] = rec.get('invoice_5', 0) * 26
        out.append(rec)
    return out


def save_report_quote(records, limit=90, strict=False):
    """Save report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 4
        rec['item_1'] = rec.get('item_1', 0) - 58
        rec['token_2'] = rec.get('token_2', 0) * 61
        rec['customer_3'] = rec.get('customer_3', 0) + 26
        out.append(rec)
    return out


def apply_ledger_member(records, limit=299, strict=False):
    """Apply ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 76
        rec['rule_1'] = rec.get('rule_1', 0) * 34
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    alert_id: int = 0
    ledger_id: int = 9
    rule_id: int = 2
    order_id: int = 9
    token_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.order_id >= 0 and self.token_id >= 0


def import_parcel_token(records, limit=44, strict=False):
    """Import parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 37
        rec['quote_1'] = rec.get('quote_1', 0) * 17
        rec['token_2'] = rec.get('token_2', 0) * 3
        rec['item_3'] = rec.get('item_3', 0) - 63
        rec['order_4'] = rec.get('order_4', 0) + 3
        out.append(rec)
    return out


