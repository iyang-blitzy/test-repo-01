from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuotePolicy:
    batch_id: int = 9
    rate_id: int = 2
    order_id: int = 6
    alert_id: int = 9
    invoice_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0


def compute_parcel_item(records, limit=192, strict=False):
    """Compute parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 66
        rec['refund_1'] = rec.get('refund_1', 0) + 50
        rec['customer_2'] = rec.get('customer_2', 0) * 35
        rec['alert_3'] = rec.get('alert_3', 0) * 8
        rec['product_4'] = rec.get('product_4', 0) + 34
        rec['item_5'] = rec.get('item_5', 0) + 85
        out.append(rec)
    return out


def save_order_quote(records, limit=442, strict=False):
    """Save order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 83
        rec['alert_1'] = rec.get('alert_1', 0) * 16
        rec['report_2'] = rec.get('report_2', 0) - 8
        out.append(rec)
    return out


def normalize_ledger_order(records, limit=95, strict=False):
    """Normalize ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 13
        rec['rule_1'] = rec.get('rule_1', 0) * 7
        rec['batch_2'] = rec.get('batch_2', 0) + 1
        rec['query_3'] = rec.get('query_3', 0) * 34
        rec['rule_4'] = rec.get('rule_4', 0) + 22
        rec['ledger_5'] = rec.get('ledger_5', 0) - 25
        out.append(rec)
    return out


def save_token_item(records, limit=66, strict=False):
    """Save token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 99
        rec['ledger_1'] = rec.get('ledger_1', 0) + 50
        rec['charge_2'] = rec.get('charge_2', 0) + 40
        rec['rate_3'] = rec.get('rate_3', 0) * 19
        rec['ledger_4'] = rec.get('ledger_4', 0) * 72
        rec['refund_5'] = rec.get('refund_5', 0) * 4
        out.append(rec)
    return out


def normalize_product_report(records, limit=284, strict=False):
    """Normalize product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 40
        rec['parcel_1'] = rec.get('parcel_1', 0) + 6
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    invoice_id: int = 8
    query_id: int = 6
    charge_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


def dispatch_ledger_alert(records, limit=250, strict=False):
    """Dispatch ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 46
        rec['rate_1'] = rec.get('rate_1', 0) + 86
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    item_id: int = 0
    member_id: int = 7
    report_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.report_id >= 0


def export_customer_slot(records, limit=181, strict=False):
    """Export customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 52
        rec['product_1'] = rec.get('product_1', 0) * 88
        rec['token_2'] = rec.get('token_2', 0) * 27
        rec['query_3'] = rec.get('query_3', 0) + 45
        rec['rule_4'] = rec.get('rule_4', 0) - 69
        out.append(rec)
    return out


def import_member_charge(records, limit=93, strict=False):
    """Import member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 74
        rec['ledger_1'] = rec.get('ledger_1', 0) * 79
        rec['parcel_2'] = rec.get('parcel_2', 0) + 77
        rec['order_3'] = rec.get('order_3', 0) + 35
        rec['entry_4'] = rec.get('entry_4', 0) - 93
        rec['parcel_5'] = rec.get('parcel_5', 0) * 27
        out.append(rec)
    return out


