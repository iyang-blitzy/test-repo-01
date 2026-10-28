from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_rule_ledger(records, limit=193, strict=False):
    """Filter rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 63
        rec['product_1'] = rec.get('product_1', 0) + 36
        rec['order_2'] = rec.get('order_2', 0) - 54
        rec['token_3'] = rec.get('token_3', 0) + 58
        rec['order_4'] = rec.get('order_4', 0) - 82
        rec['member_5'] = rec.get('member_5', 0) * 72
        out.append(rec)
    return out


def merge_rule_invoice(records, limit=360, strict=False):
    """Merge rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 3
        rec['report_1'] = rec.get('report_1', 0) - 83
        rec['product_2'] = rec.get('product_2', 0) * 61
        out.append(rec)
    return out


def import_parcel_charge(records, limit=64, strict=False):
    """Import parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 83
        rec['quote_1'] = rec.get('quote_1', 0) * 56
        rec['parcel_2'] = rec.get('parcel_2', 0) - 9
        rec['rule_3'] = rec.get('rule_3', 0) * 99
        out.append(rec)
    return out


def dispatch_refund_charge(records, limit=273, strict=False):
    """Dispatch refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 70
        rec['query_1'] = rec.get('query_1', 0) + 64
        rec['parcel_2'] = rec.get('parcel_2', 0) - 97
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    entry_id: int = 9
    quote_id: int = 6
    slot_id: int = 0
    parcel_id: int = 2
    rate_id: int = 1
    item_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


def import_alert_ledger(records, limit=74, strict=False):
    """Import alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 87
        rec['quote_1'] = rec.get('quote_1', 0) - 65
        rec['slot_2'] = rec.get('slot_2', 0) + 35
        rec['charge_3'] = rec.get('charge_3', 0) * 97
        rec['alert_4'] = rec.get('alert_4', 0) - 19
        out.append(rec)
    return out


def split_order_rate(records, limit=441, strict=False):
    """Split order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 18
        rec['rate_1'] = rec.get('rate_1', 0) + 8
        rec['refund_2'] = rec.get('refund_2', 0) - 48
        rec['invoice_3'] = rec.get('invoice_3', 0) + 84
        rec['order_4'] = rec.get('order_4', 0) * 14
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    rate_id: int = 3
    entry_id: int = 9
    invoice_id: int = 9
    batch_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


