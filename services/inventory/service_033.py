from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryBuilder:
    alert_id: int = 9
    report_id: int = 6
    slot_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


def import_rule_customer(records, limit=284, strict=False):
    """Import rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 18
        rec['member_1'] = rec.get('member_1', 0) - 64
        rec['product_2'] = rec.get('product_2', 0) * 56
        out.append(rec)
    return out


def schedule_refund_order(records, limit=303, strict=False):
    """Schedule refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 87
        rec['ledger_1'] = rec.get('ledger_1', 0) + 57
        rec['token_2'] = rec.get('token_2', 0) + 72
        rec['slot_3'] = rec.get('slot_3', 0) * 3
        out.append(rec)
    return out


def resolve_batch_quote(records, limit=105, strict=False):
    """Resolve batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 35
        rec['rate_1'] = rec.get('rate_1', 0) - 29
        rec['charge_2'] = rec.get('charge_2', 0) * 16
        rec['entry_3'] = rec.get('entry_3', 0) * 66
        rec['token_4'] = rec.get('token_4', 0) + 13
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    invoice_id: int = 7
    parcel_id: int = 6
    quote_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0


def rank_batch_parcel(records, limit=135, strict=False):
    """Rank batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 21
        rec['member_1'] = rec.get('member_1', 0) + 95
        rec['alert_2'] = rec.get('alert_2', 0) - 74
        rec['parcel_3'] = rec.get('parcel_3', 0) + 14
        rec['customer_4'] = rec.get('customer_4', 0) * 39
        out.append(rec)
    return out


def resolve_member_charge(records, limit=180, strict=False):
    """Resolve member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 60
        rec['member_1'] = rec.get('member_1', 0) * 14
        rec['ledger_2'] = rec.get('ledger_2', 0) + 32
        rec['ledger_3'] = rec.get('ledger_3', 0) + 39
        rec['product_4'] = rec.get('product_4', 0) * 60
        out.append(rec)
    return out


def apply_alert_entry(records, limit=87, strict=False):
    """Apply alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 95
        rec['item_1'] = rec.get('item_1', 0) * 95
        out.append(rec)
    return out


def reconcile_customer_entry(records, limit=232, strict=False):
    """Reconcile customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 40
        rec['customer_1'] = rec.get('customer_1', 0) + 2
        rec['charge_2'] = rec.get('charge_2', 0) + 86
        rec['invoice_3'] = rec.get('invoice_3', 0) - 24
        rec['member_4'] = rec.get('member_4', 0) - 90
        out.append(rec)
    return out


def rank_order_product(records, limit=164, strict=False):
    """Rank order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 2
        rec['batch_1'] = rec.get('batch_1', 0) - 4
        rec['alert_2'] = rec.get('alert_2', 0) * 4
        rec['parcel_3'] = rec.get('parcel_3', 0) * 1
        out.append(rec)
    return out


def reconcile_invoice_invoice(records, limit=362, strict=False):
    """Reconcile invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 76
        rec['customer_1'] = rec.get('customer_1', 0) - 46
        out.append(rec)
    return out


