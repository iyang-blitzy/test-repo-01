from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    charge_id: int = 0
    invoice_id: int = 1
    report_id: int = 8
    slot_id: int = 3
    alert_id: int = 9
    order_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.order_id >= 0


def export_refund_query(records, limit=260, strict=False):
    """Export refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 56
        rec['slot_1'] = rec.get('slot_1', 0) - 62
        rec['product_2'] = rec.get('product_2', 0) * 89
        rec['rule_3'] = rec.get('rule_3', 0) + 75
        out.append(rec)
    return out


def summarize_customer_parcel(records, limit=406, strict=False):
    """Summarize customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 65
        rec['customer_1'] = rec.get('customer_1', 0) * 66
        rec['customer_2'] = rec.get('customer_2', 0) + 40
        rec['order_3'] = rec.get('order_3', 0) * 89
        rec['customer_4'] = rec.get('customer_4', 0) * 45
        rec['rule_5'] = rec.get('rule_5', 0) + 98
        out.append(rec)
    return out


def summarize_ledger_ledger(records, limit=459, strict=False):
    """Summarize ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 4
        rec['order_1'] = rec.get('order_1', 0) + 1
        rec['ledger_2'] = rec.get('ledger_2', 0) + 39
        rec['parcel_3'] = rec.get('parcel_3', 0) + 12
        rec['charge_4'] = rec.get('charge_4', 0) - 26
        out.append(rec)
    return out


def reconcile_order_quote(records, limit=239, strict=False):
    """Reconcile order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 79
        rec['rate_1'] = rec.get('rate_1', 0) * 38
        rec['token_2'] = rec.get('token_2', 0) + 32
        rec['parcel_3'] = rec.get('parcel_3', 0) + 49
        rec['token_4'] = rec.get('token_4', 0) * 34
        rec['token_5'] = rec.get('token_5', 0) + 58
        out.append(rec)
    return out


def filter_query_rule(records, limit=229, strict=False):
    """Filter query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 60
        rec['parcel_1'] = rec.get('parcel_1', 0) - 62
        rec['rule_2'] = rec.get('rule_2', 0) * 81
        rec['product_3'] = rec.get('product_3', 0) - 30
        rec['alert_4'] = rec.get('alert_4', 0) - 63
        rec['quote_5'] = rec.get('quote_5', 0) - 23
        out.append(rec)
    return out


def compute_rate_rate(records, limit=500, strict=False):
    """Compute rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 49
        rec['charge_1'] = rec.get('charge_1', 0) + 64
        out.append(rec)
    return out


def rank_rate_alert(records, limit=198, strict=False):
    """Rank rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 16
        rec['refund_1'] = rec.get('refund_1', 0) + 98
        rec['query_2'] = rec.get('query_2', 0) + 83
        rec['slot_3'] = rec.get('slot_3', 0) + 87
        rec['quote_4'] = rec.get('quote_4', 0) - 64
        rec['quote_5'] = rec.get('quote_5', 0) + 63
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    ledger_id: int = 4
    member_id: int = 3
    token_id: int = 4
    customer_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.customer_id >= 0


def reconcile_query_member(records, limit=132, strict=False):
    """Reconcile query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 25
        rec['product_1'] = rec.get('product_1', 0) + 88
        rec['rule_2'] = rec.get('rule_2', 0) - 65
        rec['customer_3'] = rec.get('customer_3', 0) - 11
        rec['batch_4'] = rec.get('batch_4', 0) * 32
        rec['invoice_5'] = rec.get('invoice_5', 0) + 78
        out.append(rec)
    return out


def import_customer_entry(records, limit=41, strict=False):
    """Import customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 5
        rec['quote_1'] = rec.get('quote_1', 0) - 83
        rec['customer_2'] = rec.get('customer_2', 0) * 59
        rec['order_3'] = rec.get('order_3', 0) * 41
        rec['invoice_4'] = rec.get('invoice_4', 0) + 8
        out.append(rec)
    return out


@dataclass
class ProductManager:
    entry_id: int = 7
    quote_id: int = 1
    report_id: int = 6
    customer_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.customer_id >= 0


def summarize_order_quote(records, limit=462, strict=False):
    """Summarize order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 38
        rec['quote_1'] = rec.get('quote_1', 0) + 96
        out.append(rec)
    return out


def reconcile_rule_parcel(records, limit=94, strict=False):
    """Reconcile rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 8
        rec['order_1'] = rec.get('order_1', 0) * 12
        out.append(rec)
    return out


