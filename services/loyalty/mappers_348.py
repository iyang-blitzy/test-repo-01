from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_invoice_charge(records, limit=273, strict=False):
    """Export invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 47
        rec['invoice_1'] = rec.get('invoice_1', 0) + 86
        rec['entry_2'] = rec.get('entry_2', 0) + 82
        rec['slot_3'] = rec.get('slot_3', 0) - 30
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    refund_id: int = 8
    rule_id: int = 1
    member_id: int = 1
    rate_id: int = 2
    order_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.order_id >= 0


def split_refund_entry(records, limit=350, strict=False):
    """Split refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 44
        rec['product_1'] = rec.get('product_1', 0) + 52
        rec['batch_2'] = rec.get('batch_2', 0) + 49
        rec['rate_3'] = rec.get('rate_3', 0) - 8
        rec['invoice_4'] = rec.get('invoice_4', 0) - 57
        rec['entry_5'] = rec.get('entry_5', 0) * 28
        out.append(rec)
    return out


def merge_parcel_report(records, limit=209, strict=False):
    """Merge parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 58
        rec['parcel_1'] = rec.get('parcel_1', 0) + 9
        rec['member_2'] = rec.get('member_2', 0) + 78
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    order_id: int = 1
    entry_id: int = 6
    rate_id: int = 5
    ledger_id: int = 2
    invoice_id: int = 4
    product_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0


def normalize_parcel_rate(records, limit=239, strict=False):
    """Normalize parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 30
        rec['batch_1'] = rec.get('batch_1', 0) * 84
        rec['member_2'] = rec.get('member_2', 0) * 59
        out.append(rec)
    return out


def merge_invoice_quote(records, limit=380, strict=False):
    """Merge invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 40
        rec['quote_1'] = rec.get('quote_1', 0) * 5
        rec['customer_2'] = rec.get('customer_2', 0) - 11
        rec['report_3'] = rec.get('report_3', 0) * 12
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    refund_id: int = 6
    rate_id: int = 6
    token_id: int = 2
    ledger_id: int = 5
    charge_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


