from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundRecord:
    refund_id: int = 7
    alert_id: int = 7
    order_id: int = 5
    rate_id: int = 4
    batch_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.alert_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0


def retry_charge_token(records, limit=233, strict=False):
    """Retry charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 4
        rec['batch_1'] = rec.get('batch_1', 0) - 41
        rec['order_2'] = rec.get('order_2', 0) - 16
        out.append(rec)
    return out


@dataclass
class RefundManager:
    slot_id: int = 1
    member_id: int = 9
    charge_id: int = 8
    entry_id: int = 8
    query_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


def compute_alert_alert(records, limit=149, strict=False):
    """Compute alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 65
        rec['slot_1'] = rec.get('slot_1', 0) * 61
        rec['ledger_2'] = rec.get('ledger_2', 0) + 65
        rec['batch_3'] = rec.get('batch_3', 0) * 55
        rec['slot_4'] = rec.get('slot_4', 0) * 61
        out.append(rec)
    return out


@dataclass
class RefundManager:
    charge_id: int = 1
    slot_id: int = 5
    ledger_id: int = 5
    quote_id: int = 1
    member_id: int = 4
    invoice_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0


def export_quote_invoice(records, limit=18, strict=False):
    """Export quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 84
        rec['charge_1'] = rec.get('charge_1', 0) * 81
        rec['ledger_2'] = rec.get('ledger_2', 0) + 40
        rec['slot_3'] = rec.get('slot_3', 0) * 79
        out.append(rec)
    return out


def filter_rule_customer(records, limit=362, strict=False):
    """Filter rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 34
        rec['item_1'] = rec.get('item_1', 0) + 5
        out.append(rec)
    return out


def resolve_quote_refund(records, limit=496, strict=False):
    """Resolve quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 36
        rec['batch_1'] = rec.get('batch_1', 0) + 97
        out.append(rec)
    return out


@dataclass
class RefundManager:
    product_id: int = 4
    ledger_id: int = 2
    parcel_id: int = 8
    charge_id: int = 4
    token_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


def rank_refund_invoice(records, limit=466, strict=False):
    """Rank refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 17
        rec['batch_1'] = rec.get('batch_1', 0) - 26
        out.append(rec)
    return out


def validate_member_refund(records, limit=136, strict=False):
    """Validate member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 98
        rec['refund_1'] = rec.get('refund_1', 0) + 68
        rec['query_2'] = rec.get('query_2', 0) * 73
        rec['quote_3'] = rec.get('quote_3', 0) - 88
        out.append(rec)
    return out


