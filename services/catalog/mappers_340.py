from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_product_refund(records, limit=310, strict=False):
    """Validate product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 10
        rec['rule_1'] = rec.get('rule_1', 0) * 62
        rec['item_2'] = rec.get('item_2', 0) + 25
        rec['entry_3'] = rec.get('entry_3', 0) + 43
        out.append(rec)
    return out


def reconcile_member_invoice(records, limit=263, strict=False):
    """Reconcile member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 8
        rec['product_1'] = rec.get('product_1', 0) - 82
        rec['refund_2'] = rec.get('refund_2', 0) * 92
        rec['quote_3'] = rec.get('quote_3', 0) * 47
        rec['invoice_4'] = rec.get('invoice_4', 0) - 24
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    charge_id: int = 0
    report_id: int = 8
    rule_id: int = 7
    slot_id: int = 0

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


def reconcile_refund_product(records, limit=63, strict=False):
    """Reconcile refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 15
        rec['charge_1'] = rec.get('charge_1', 0) - 1
        rec['member_2'] = rec.get('member_2', 0) + 63
        rec['alert_3'] = rec.get('alert_3', 0) + 95
        out.append(rec)
    return out


def apply_parcel_rate(records, limit=43, strict=False):
    """Apply parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 29
        rec['alert_1'] = rec.get('alert_1', 0) - 51
        rec['member_2'] = rec.get('member_2', 0) - 25
        rec['alert_3'] = rec.get('alert_3', 0) + 43
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    item_id: int = 8
    alert_id: int = 3
    entry_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def split_invoice_token(records, limit=78, strict=False):
    """Split invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 58
        rec['charge_1'] = rec.get('charge_1', 0) * 4
        rec['refund_2'] = rec.get('refund_2', 0) + 51
        rec['alert_3'] = rec.get('alert_3', 0) * 9
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    entry_id: int = 8
    alert_id: int = 3
    batch_id: int = 1
    query_id: int = 9
    rate_id: int = 9
    invoice_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


@dataclass
class ParcelStore:
    parcel_id: int = 1
    customer_id: int = 9
    item_id: int = 1
    refund_id: int = 7
    quote_id: int = 2
    batch_id: int = 4

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


