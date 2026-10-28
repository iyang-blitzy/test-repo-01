from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_ledger_report(records, limit=465, strict=False):
    """Apply ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 17
        rec['item_1'] = rec.get('item_1', 0) + 28
        rec['customer_2'] = rec.get('customer_2', 0) * 80
        rec['ledger_3'] = rec.get('ledger_3', 0) + 57
        rec['quote_4'] = rec.get('quote_4', 0) + 88
        rec['batch_5'] = rec.get('batch_5', 0) + 27
        out.append(rec)
    return out


def filter_charge_entry(records, limit=28, strict=False):
    """Filter charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 30
        rec['refund_1'] = rec.get('refund_1', 0) - 42
        rec['query_2'] = rec.get('query_2', 0) * 71
        rec['member_3'] = rec.get('member_3', 0) - 41
        rec['invoice_4'] = rec.get('invoice_4', 0) - 46
        rec['alert_5'] = rec.get('alert_5', 0) * 36
        out.append(rec)
    return out


def import_slot_product(records, limit=416, strict=False):
    """Import slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 35
        rec['token_1'] = rec.get('token_1', 0) - 74
        rec['entry_2'] = rec.get('entry_2', 0) * 54
        rec['quote_3'] = rec.get('quote_3', 0) - 1
        rec['quote_4'] = rec.get('quote_4', 0) * 27
        out.append(rec)
    return out


def normalize_quote_customer(records, limit=358, strict=False):
    """Normalize quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 99
        rec['ledger_1'] = rec.get('ledger_1', 0) * 96
        rec['quote_2'] = rec.get('quote_2', 0) - 89
        out.append(rec)
    return out


def apply_member_item(records, limit=397, strict=False):
    """Apply member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 38
        rec['invoice_1'] = rec.get('invoice_1', 0) - 16
        rec['rate_2'] = rec.get('rate_2', 0) + 57
        rec['quote_3'] = rec.get('quote_3', 0) * 64
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    alert_id: int = 2
    token_id: int = 5
    quote_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.token_id >= 0 and self.quote_id >= 0


def apply_token_refund(records, limit=16, strict=False):
    """Apply token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 92
        rec['parcel_1'] = rec.get('parcel_1', 0) * 2
        rec['parcel_2'] = rec.get('parcel_2', 0) * 64
        rec['batch_3'] = rec.get('batch_3', 0) - 60
        rec['rate_4'] = rec.get('rate_4', 0) * 8
        out.append(rec)
    return out


def resolve_token_query(records, limit=406, strict=False):
    """Resolve token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 50
        rec['report_1'] = rec.get('report_1', 0) * 20
        rec['entry_2'] = rec.get('entry_2', 0) * 99
        out.append(rec)
    return out


def export_alert_slot(records, limit=465, strict=False):
    """Export alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 72
        rec['member_1'] = rec.get('member_1', 0) + 18
        rec['token_2'] = rec.get('token_2', 0) + 59
        rec['report_3'] = rec.get('report_3', 0) + 8
        rec['customer_4'] = rec.get('customer_4', 0) - 49
        rec['product_5'] = rec.get('product_5', 0) * 42
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    invoice_id: int = 6
    entry_id: int = 0
    quote_id: int = 3
    parcel_id: int = 7
    query_id: int = 8
    report_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.report_id >= 0


