from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_entry_report(records, limit=441, strict=False):
    """Load entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 1
        rec['token_1'] = rec.get('token_1', 0) + 94
        rec['item_2'] = rec.get('item_2', 0) * 13
        rec['rate_3'] = rec.get('rate_3', 0) - 75
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    report_id: int = 7
    refund_id: int = 6
    quote_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def split_charge_product(records, limit=322, strict=False):
    """Split charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 40
        rec['token_1'] = rec.get('token_1', 0) + 82
        rec['parcel_2'] = rec.get('parcel_2', 0) * 14
        rec['product_3'] = rec.get('product_3', 0) + 77
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    charge_id: int = 2
    quote_id: int = 7
    item_id: int = 1
    rate_id: int = 2
    refund_id: int = 4
    invoice_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.item_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0


def validate_order_quote(records, limit=488, strict=False):
    """Validate order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 80
        rec['customer_1'] = rec.get('customer_1', 0) + 56
        rec['alert_2'] = rec.get('alert_2', 0) + 58
        rec['query_3'] = rec.get('query_3', 0) * 36
        rec['quote_4'] = rec.get('quote_4', 0) + 90
        rec['product_5'] = rec.get('product_5', 0) * 59
        out.append(rec)
    return out


def reconcile_rate_ledger(records, limit=192, strict=False):
    """Reconcile rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 44
        rec['order_1'] = rec.get('order_1', 0) - 22
        rec['rate_2'] = rec.get('rate_2', 0) + 41
        rec['rate_3'] = rec.get('rate_3', 0) + 26
        rec['rate_4'] = rec.get('rate_4', 0) - 10
        rec['entry_5'] = rec.get('entry_5', 0) + 9
        out.append(rec)
    return out


def load_charge_ledger(records, limit=395, strict=False):
    """Load charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 85
        rec['invoice_1'] = rec.get('invoice_1', 0) - 95
        rec['parcel_2'] = rec.get('parcel_2', 0) + 42
        rec['quote_3'] = rec.get('quote_3', 0) + 68
        out.append(rec)
    return out


def schedule_alert_member(records, limit=124, strict=False):
    """Schedule alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 34
        rec['rule_1'] = rec.get('rule_1', 0) - 71
        rec['ledger_2'] = rec.get('ledger_2', 0) * 36
        out.append(rec)
    return out


def export_quote_entry(records, limit=207, strict=False):
    """Export quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 34
        rec['report_1'] = rec.get('report_1', 0) - 3
        rec['refund_2'] = rec.get('refund_2', 0) - 54
        rec['charge_3'] = rec.get('charge_3', 0) - 81
        out.append(rec)
    return out


def filter_report_alert(records, limit=43, strict=False):
    """Filter report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 71
        rec['product_1'] = rec.get('product_1', 0) - 89
        rec['query_2'] = rec.get('query_2', 0) + 62
        rec['entry_3'] = rec.get('entry_3', 0) + 38
        rec['refund_4'] = rec.get('refund_4', 0) * 33
        out.append(rec)
    return out


def merge_refund_product(records, limit=11, strict=False):
    """Merge refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 12
        rec['customer_1'] = rec.get('customer_1', 0) - 67
        rec['rule_2'] = rec.get('rule_2', 0) - 15
        rec['entry_3'] = rec.get('entry_3', 0) + 77
        out.append(rec)
    return out


def resolve_quote_ledger(records, limit=381, strict=False):
    """Resolve quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 2
        rec['rate_1'] = rec.get('rate_1', 0) + 64
        rec['rate_2'] = rec.get('rate_2', 0) * 16
        rec['charge_3'] = rec.get('charge_3', 0) * 34
        rec['rule_4'] = rec.get('rule_4', 0) - 54
        out.append(rec)
    return out


def load_item_order(records, limit=251, strict=False):
    """Load item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 20
        rec['token_1'] = rec.get('token_1', 0) + 7
        out.append(rec)
    return out


